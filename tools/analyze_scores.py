import re, json, statistics as st, collections
txt=open('/tmp/batch/scores.txt').read(); meta=json.load(open('/tmp/batch/meta.json'))
NM={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def midi(n):
    m=re.match(r'([A-G]#?)(-?\d)',n); return 12*(int(m.group(2))+1)+NM[m.group(1)]
pats={}
for blk in re.split(r'^### ',txt,flags=re.M)[1:]:
    pid=blk[:3]; bars={}
    for line in blk.splitlines()[1:]:
        m=re.match(r'\s*bar\s+(\d+):\s*(.*)',line)
        if not m: continue
        b=int(m.group(1)); notes=[]
        for t in re.finditer(r'(\d+):([A-G]#?-?\d)\[(\d+)\]\(([\d.]+)\)(\S*)',m.group(2)):
            notes.append(dict(step=int(t.group(1)),p=midi(t.group(2)),deg=int(t.group(3)),len=float(t.group(4)),fl=t.group(5)))
        bars[b]=notes
    pats[pid]=bars
F={}
for pid,bars in pats.items():
    seq=[n for b in range(1,17) for n in bars[b]]
    ps=[n['p'] for n in seq]
    iv=[abs(b-a) for a,b in zip(ps,ps[1:])]
    nz=[i for i in iv if i>0]
    snd=[b for b in range(1,17) if bars[b]]
    run=mx=0
    for b in range(1,17):
        run=run+1 if not bars[b] else 0; mx=max(mx,run)
    hi=max(ps); peakbar=next(b for b in range(1,17) if any(n['p']==hi for n in bars[b]))
    lr=1;c=1
    for a,b in zip(ps,ps[1:]):
        c=c+1 if a==b else 1; lr=max(lr,c)
    rh=lambda b: tuple((n['step'],n['len']) for n in bars[b])
    pc=lambda b: tuple((n['step'],n['p']) for n in bars[b])
    rhs=[rh(b) for b in snd]; pcs=[pc(b) for b in snd]
    cad=[pc(b) for b in (4,8,12,16)]
    f=dict(notes=len(seq),sound=len(snd),silent=16-len(snd),maxSil=mx,distP=len(set(ps)),range=hi-min(ps),
      peakBar=peakbar,peak9_12=int(9<=peakbar<=12),
      step=round(sum(1 for i in nz if i<=2)/max(1,len(iv)),2),third=round(sum(1 for i in nz if i in(3,4))/max(1,len(iv)),2),
      leap=round(sum(1 for i in iv if i>=5)/max(1,len(iv)),2),rep=round(sum(1 for i in iv if i==0)/max(1,len(iv)),2),
      tt7=sum(1 for i in iv if i%12 in(6,11)),sameRun=lr,root=round(sum(1 for n in seq if n['deg']==0)/len(seq),2),
      off=round(sum(1 for n in seq if n['step']%2)/len(seq),2),dRhy=len(set(rhs)),dPC=len(set(pcs)),
      b1ret=sum(1 for b in snd[1:] if rh(b)==rh(snd[0])) if snd else 0,
      cadDist=len(set(cad)),gl=sum('~gl' in n['fl'] for n in seq),chr=sum('*chrom' in n['fl'] for n in seq),
      thr=sum('!throw' in n['fl'] for n in seq),single=sum(1 for b in snd if len(bars[b])==1),
      endRoot=int(seq[-1]['deg']==0) if seq else 0, endDeg=seq[-1]['deg'] if seq else -1,
      dRatio=round(len(set(rhs))/max(1,len(snd)),2), pcRatio=round(len(set(pcs))/max(1,len(snd)),2))
    F[pid]=f
keys=list(next(iter(F.values())).keys())
print('pid sc  sp  cell '+' '.join(k[:6].rjust(6) for k in keys))
for pid,f in F.items():
    m=meta[pid]; print(pid,m['leadScale'][:4],m['leadSpace'][:3],m['cell'],' '.join(str(f[k]).rjust(6) for k in keys))
# badness direction: higher=worse
bad={'maxSil':1,'distP':-1,'range':-1,'leap':1,'tt7':1,'sameRun':1,'root':1,'dRatio':-1,'pcRatio':-1,'b1ret':1,'single':1,'rep':1,'step':-1}
flags=collections.defaultdict(list)
for k,d in bad.items():
    vals=sorted(F,key=lambda p:-d*F[p][k])  # worst first
    thr=F[vals[5]][k]
    for p in F:
        if (d>0 and F[p][k]>=thr and F[p][k]>min(F[q][k] for q in F)) or (d<0 and F[p][k]<=thr and F[p][k]<max(F[q][k] for q in F)): flags[p].append(k)
print('\nOUTLIERS (>=3 worst-20% features):')
for p in sorted(F,key=lambda p:-len(flags[p])):
    if len(flags[p])>=3: print(p,meta[p]['leadScale'],meta[p]['leadSpace'],meta[p]['cell'],flags[p])
def grp(name,fn):
    g=collections.defaultdict(list)
    for p in F: g[fn(meta[p])].append(p)
    print('\nBY',name)
    ks=['notes','silent','maxSil','distP','range','step','leap','rep','tt7','root','off','dRatio','pcRatio','b1ret','cadDist','single','peak9_12','endRoot']
    print('grp     n '+' '.join(k[:6].rjust(6) for k in ks))
    for gk,ps in sorted(g.items(),key=str):
        print(str(gk).ljust(7),len(ps),' '.join(str(round(st.mean(F[p][k] for p in ps),2)).rjust(6) for k in ks))
grp('space',lambda m:m['leadSpace']); grp('cell',lambda m:'cell' if m['cell'] else 'none'); grp('scale',lambda m:m['leadScale'])
print('\nendDeg',collections.Counter(F[p]['endDeg'] for p in F))
print('peakBar',collections.Counter(F[p]['peakBar'] for p in F))
# global: bars identical across patterns
allb=collections.Counter(tuple((n['step'],n['len']) for n in pats[p][b]) for p in pats for b in range(1,17) if pats[p][b])
print('top rhythms',allb.most_common(6))
print('score', sorted(((len(flags[p]),p) for p in F)))
json.dump(F,open('/tmp/batch/analysis/features.json','w'))
