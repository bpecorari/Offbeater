import re,json,statistics as stt,collections,sys
src=open('/tmp/batch/analysis/analyze.py').read().split('keys=list')[0]
def run(path):
    g={'__name__':'x'};code=src.replace("open('/tmp/batch/scores.txt')",f"open('{path}')");exec(code,g);F,pats=g['F'],g['pats']
    out={}
    for k in ['silent','maxSil','single','step','leap','rep','tt7','sameRun','root','dRatio','b1ret','cadDist','peak9_12']:
        out[k]=round(stt.mean(F[p][k] for p in F),2)
    climax=0;b13=0;b16=collections.Counter();held3=0;stub=0
    for p,bars in pats.items():
        A=[n['p'] for b in range(1,9) for n in bars[b]];B=[n['p'] for b in range(9,13) for n in bars[b]]
        if A and B and max(B)>=max(A)+3: climax+=1
        if [(n['step'],n['p']) for n in bars[13]]==[(n['step'],n['p']) for n in bars[1]]: b13+=1
        b16[tuple((n['step'],n['len']) for n in bars[16])]+=1
        for b in range(1,17):
            for n in bars[b]:
                if n['deg'] in (3,4) and n['len']>=4: held3+=1
            if b%4 in (2,) and len(bars[b])<3: stub+=1
    out.update(climaxB3=f'{climax}/30',bar13copy=f'{b13}/30',bar16sameRhythm=b16.most_common(1)[0][1],held3rd=held3,answerBarsUnder3=stub)
    return out
a=run('/tmp/batch/scores_v1.txt');b=run('/tmp/batch/scores_v2.txt')
for k in a: print(k.ljust(18),str(a[k]).rjust(8),'->',str(b[k]).rjust(8))
