import statistics as S,sys
src=open('/tmp/batch/analysis/analyze.py').read().split('keys=list')[0]
def run(path):
  g={};exec(src.replace("open('/tmp/batch/scores.txt')",f"open('{path}')"),g);pats=g['pats']
  R=dict(steps=[],leaps=[],dirRuns=[],distPh=[],rootFifth=[],endsTension=[],newBars=[],rep3=[],bad=[])
  for p,bars in pats.items():
    seq=[n for b in range(1,17) for n in bars[b]];ps=[n['p'] for n in seq];dg=[n['deg'] for n in seq]
    iv=[abs(b-a) for a,b in zip(ps,ps[1:])]
    R['steps'].append(sum(1 for i in iv if 0<i<=2)/len(iv));R['leaps'].append(sum(1 for i in iv if i>=5)/len(iv))
    R['bad'].append(sum(1 for i in iv if i in(6,10,11) or i>12))
    R['dirRuns'].append(sum(1 for i in range(len(ps)-3) if all(ps[i+j]<ps[i+j+1] for j in range(3)) or all(ps[i+j]>ps[i+j+1] for j in range(3))))
    R['distPh'].append(S.mean(len(set(n['p'] for b in range(k,k+4) for n in bars[b])) for k in (1,5,9,13)))
    R['rootFifth'].append(sum(1 for d in dg if d in(0,7))/len(dg))
    R['rep3'].append(sum(1 for i in range(len(ps)-2) if ps[i]==ps[i+1]==ps[i+2]))
    ends=0
    for b in range(1,17):
      if bars[b]:
        nxt=bars[b+1] if b<16 else []
        last=bars[b][-1]
        if (not nxt or nxt[0]['step']>=4 or last['len']>=6) and last['deg'] not in (0,7) and '*chrom' not in last['fl']: ends+=1
    R['endsTension'].append(ends)
    sig=[tuple((n['step'],n['p']) for n in bars[b]) for b in range(1,17) if bars[b]]
    R['newBars'].append(len(set(sig))/max(1,len(sig)))
  return {k:round(S.mean(v),2) for k,v in R.items()}
for lab,pth in (('antes (v2)','/tmp/batch/scores_v2.txt'),('call','/tmp/batch/scores_call.txt'),('micro','/tmp/batch/scores_micro.txt')):
  print(lab.ljust(11),run(pth))
