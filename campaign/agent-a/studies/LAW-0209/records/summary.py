from loss import *
seen=rows('detectors.csv')
assert len(seen)==len(raw)==2624
for a,b in zip(seen,raw):
    for k in ['key','mode','b','r','mass','window']:assert a[k]==b[k]
    if a['closed']:assert a['accepted']==0
print('group mass size T L both blanksT L outage resets accepted packets bits sourceUpperTicks')
for g in ['fixed8','fixed256','poisson8','poisson256','b1','b4','b16','b64']:
    for m,_ in cases:
        P=[q for q in seen if q['mass']==m and q['window']==1 and ('b'+str(q['b']) if q['b'] else q['mode']+('256' if q['r'] else '8'))==g]
        print(g,m,len(P),*[sum(x[k]==1 for x in P) for k in ['time','arm','both']],
          *[sum(x[k]<0 for x in P) for k in ['time','arm']],*[sum(x[k] for x in P) for k in ['closed','resets','accepted','packets','bits','sourceUpper']])
for data in [raw,seen]:
    print('totals long T L both sample census',*[sum(q[k]==1 for q in data if q['window']==1) for k in ['time','arm','both']])
    print('totals short blanks T L',*[sum(q[k]==-1 for q in data if q['window']==0) for k in ['time','arm']])
