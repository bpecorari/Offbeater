import re,sys,statistics as st,collections as C,math
NM={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def parse(fn):
    pats={};cur=None
    for l in open(fn):
        m=re.match(r'### (P\d+)',l)
        if m: cur=m.group(1);pats[cur]={'hdr':l.strip(),'bars':[]};continue
        m=re.match(r'\s*bar\s+(\d+):(.*)',l)
        if m and cur:
            notes=[]
            for t in re.finditer(r'(\d+):([A-G]#?)(-?\d)\[(\d+)\]\(([\d.]+)\)([*~!a-z]*)',m.group(2)):
                s,n,o,d,L,f=t.groups()
                notes.append(dict(s=int(s),p=NM[n]+12*(int(o)+1),d=int(d),L=float(L),f=f))
            pats[cur]['bars'].append(notes)
    return pats
REST={0,3,4,7}
def sgn(x): return (x>0)-(x<0)
def contour(ps):
    d=[sgn(b-a) for a,b in zip(ps,ps[1:])]; d=[x for x in d if x]
    if len(ps)<3 or not d: return 'flat/short'
    ch=sum(1 for a,b in zip(d,d[1:]) if a!=b)
    if ch==0: return 'rising' if d[0]>0 else 'falling'
    if ch==1: return 'arch' if d[0]>0 else 'valley'
    return 'zigzag'
def feats(P):
    bars=P['bars'];ne=[b for b in bars if b];allN=[n for b in bars for n in b]
    F={};n=len(allN)
    F['notes_total']=n
    F['onsets/bar(all)']=n/16
    F['onsets/bar(nonempty)']=n/len(ne)
    F['empty_bar_share']=1-len(ne)/16
    F['beat_share']=sum(x['s']%4==0 for x in allN)/n
    F['8off_share']=sum(x['s']%4==2 for x in allN)/n
    F['16ea_share']=sum(x['s']%2==1 for x in allN)/n
    F['downbeat0_share']=sum(x['s']==0 for x in allN)/n
    F['bars_first_not0']=sum(b[0]['s']!=0 for b in ne)/len(ne)
    F['rest_deg_share']=sum(x['d'] in REST for x in allN)/n
    strong=[x for x in allN if x['s']%4==0 or x['L']>=3]
    F['rest_on_strong/long']=sum(x['d'] in REST for x in strong)/max(1,len(strong))
    F['tension_on_strong/long_per_bar']=sum(x['d'] not in REST for x in strong)/16
    longs=[x for x in allN if x['L']>=3]
    F['long_note_share']=len(longs)/n
    F['tension_long_share']=sum(x['d'] not in REST for x in longs)/max(1,len(longs)) if longs else 0
    F['mean_len']=st.mean(x['L'] for x in allN)
    F['glide_share']=sum('~gl' in x['f'] for x in allN)/n
    F['chrom_share']=sum('*chrom' in x['f'] for x in allN)/n
    ps=[x['p'] for x in allN];iv=[abs(b-a) for a,b in zip(ps,ps[1:])]
    k=len(iv)
    F['iv_repeat']=sum(i==0 for i in iv)/k
    F['iv_step1-2']=sum(1<=i<=2 for i in iv)/k
    F['iv_3rd3-4']=sum(3<=i<=4 for i in iv)/k
    F['iv_4/5_5-7']=sum(5<=i<=7 for i in iv)/k
    F['iv_large>7']=sum(i>7 for i in iv)/k
    F['iv_ugly(6,10,11,>12)']=sum(i in(6,10,11) or i>12 for i in iv)/k
    F['iv_mean']=st.mean(iv)
    F['deg_m2(1) share']=sum(x['d']==1 for x in allN)/n
    F['deg_b6(8) share']=sum(x['d']==8 for x in allN)/n
    F['deg_4(5) share']=sum(x['d']==5 for x in allN)/n
    F['pcs/bar']=st.mean(len({x['d'] for x in b}) for b in ne)
    F['pcs/4bars']=st.mean(len({x['d'] for b in bars[i:i+4] for x in b}) for i in range(0,16,4))
    F['pcs_total']=len({x['d'] for x in allN})
    F['pitches_total']=len(set(ps))
    F['span/bar']=st.mean(max(x['p'] for x in b)-min(x['p'] for x in b) for b in ne)
    F['span_total']=max(ps)-min(ps)
    F['mean_pitch']=st.mean(ps)
    jumps=[];last=None
    for b in bars:
        if b:
            if last is not None: jumps.append(abs(b[0]['p']-last))
            last=b[-1]['p']
    F['bar_jump_mean']=st.mean(jumps); F['bar_jump>=7_share']=sum(j>=7 for j in jumps)/len(jumps)
    on=[set(x['s'] for x in b) for b in bars]; ct=[tuple(sgn(b2['p']-b1['p']) for b1,b2 in zip(b,b[1:])) for b in bars]
    jac=[];cm=[];exact=[]
    for i in range(15):
        if bars[i] and bars[i+1]:
            jac.append(len(on[i]&on[i+1])/len(on[i]|on[i+1])); cm.append(ct[i]==ct[i+1])
            exact.append([(x['s'],x['p']) for x in bars[i]]==[(x['s'],x['p']) for x in bars[i+1]])
    F['adj_onset_jaccard']=st.mean(jac) if jac else float('nan')
    F['adj_contour_same']=st.mean(cm) if cm else float('nan')
    # 2-bar-lag similarity (phrase-to-phrase), all non-empty pairs
    j2=[len(on[i]&on[i+2])/len(on[i]|on[i+2]) for i in range(14) if bars[i] and bars[i+2]]
    F['lag2_onset_jaccard']=st.mean(j2)
    r0=on[0];c0=ct[0]
    F['bars_sharing_bar1_rhythm']=sum(o==r0 for o in on[1:] if o)/ (len(ne)-1)
    F['bars_sharing_bar1_contour']=sum(c==c0 for c,b in zip(ct[1:],bars[1:]) if b)/(len(ne)-1)
    F['distinct_rhythms/nonempty']=len({frozenset(o) for o in on if o})/len(ne)
    cts=[contour([x['p'] for x in b]) for b in ne]
    for t in ['rising','falling','arch','valley','zigzag','flat/short']: F['ct_'+t]=cts.count(t)/len(cts)
    dc=[];
    for b in ne:
        d=[sgn(y['p']-x['p']) for x,y in zip(b,b[1:])];d=[q for q in d if q]
        if len(b)>=3: dc.append(sum(1 for a,c in zip(d,d[1:]) if a!=c)/len(b))
    F['zigzag_rate']=st.mean(dc)
    # whole-line direction changes per note
    d=[sgn(b-a) for a,b in zip(ps,ps[1:])];d=[q for q in d if q]
    F['line_dirchg/note']=sum(1 for a,c in zip(d,d[1:]) if a!=c)/n
    # IOI and gaps
    abs_on=[16*i+x['s'] for i,b in enumerate(bars) for x in b]
    ioi=[b-a for a,b in zip(abs_on,abs_on[1:])]
    F['ioi_cv']=st.pstdev(ioi)/st.mean(ioi)
    F['distinct_ioi']=len(set(ioi))
    F['silence_gaps>=8_per16']=sum(g>=8 for g in ioi)
    ends=[b[-1]for b in ne]
    F['bar_end_rest_deg']=sum(e['d'] in REST for e in ends)/len(ends)
    F['bar_end_root']=sum(e['d']==0 for e in ends)/len(ends)
    return F
S={k:parse(f'/tmp/batch/scores_{k}.txt') for k in ('call','micro')}
FF={k:{p:feats(v) for p,v in S[k].items()} for k in S}
keys=list(next(iter(FF['call'].values())).keys())
rows=[]
for f in keys:
    a=[FF['call'][p][f] for p in FF['call']];b=[FF['micro'][p][f] for p in FF['micro']]
    a=[x for x in a if x==x];b=[x for x in b if x==x]
    ma,mb=st.mean(a),st.mean(b);sd=math.sqrt((st.pvariance(a)+st.pvariance(b))/2) or 1e-9
    rows.append((abs(ma-mb)/sd,f,ma,mb,(ma-mb)/sd))
rows.sort(reverse=True)
print(f"{'feature':34s} {'C&R':>8s} {'Micro':>8s} {'d':>7s}")
for e,f,ma,mb,d in rows: print(f"{f:34s} {ma:8.3f} {mb:8.3f} {d:7.2f}")
# micro-unlikeness per C&R pattern: z-distance to micro distribution over top features
top=[f for e,f,*_ in rows[:14] if e<50]
top=[f for f in top if f not in('adj_onset_jaccard','adj_contour_same')]
mv=lambda f:[FF['micro'][p][f] for p in FF['micro'] if FF['micro'][p][f]==FF['micro'][p][f]]
mstat={f:(st.mean(mv(f)),st.pstdev(mv(f))) for f in top}
print('\nTop feats used:',top)
sc=[]
for p,F in FF['call'].items():
    z={f:(F[f]-mstat[f][0])/max(mstat[f][1],0.05*abs(mstat[f][0])+0.02) for f in top}
    sc.append((math.sqrt(st.mean(v*v for v in z.values())),p,sorted(z.items(),key=lambda x:-abs(x[1]))[:4]))
sc.sort(reverse=True)
for s,p,z in sc: print(p,S['call'][p]['hdr'][9:],f"{s:.1f}",[(f,round(v,1)) for f,v in z])
print('\nper-pattern C&R key feats')
for p,F in FF['call'].items(): print(p,{k:round(F[k],2) for k in ['onsets/bar(all)','beat_share','16ea_share','rest_deg_share','tension_on_strong/long_per_bar','iv_ugly(6,10,11,>12)','iv_mean','bar_jump_mean','zigzag_rate','pcs/4bars','adj_onset_jaccard','bars_sharing_bar1_rhythm','glide_share']})
# onset step histograms
for k in S:
    h=C.Counter(x['s'] for v in S[k].values() for b in v['bars'] for x in b);t=sum(h.values())
    print(k,' '.join(f"{s}:{h[s]/t:.2f}" for s in range(16)))
    h=C.Counter(x['d'] for v in S[k].values() for b in v['bars'] for x in b);t=sum(h.values())
    print(k,'deg',sorted((d,round(c/t,2)) for d,c in h.items()))
    iv=C.Counter();
    for v in S[k].values():
        ps=[x['p'] for b in v['bars'] for x in b];iv.update(abs(b-a) for a,b in zip(ps,ps[1:]))
    t=sum(iv.values());print(k,'iv',sorted((d,round(c/t,3)) for d,c in iv.items()))
    print(k,'rhythm sets top',C.Counter(tuple(x['s'] for x in b) for v in S[k].values() for b in v['bars'] if b).most_common(8))
