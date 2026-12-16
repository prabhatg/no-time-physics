from sprinkle import paired
from common import intervals
import numpy as np
P,R,_,_=paired(4,128,12015)
L=R&(intervals(R)==0)
paths=[[] for _ in P];paths[0]=[(0,)]
for v in range(1,len(P)):
    for i in np.flatnonzero(L[:,v]):
        paths[v].extend(p+(v,) for p in paths[i])
def rank(P):
    piv={}
    for p in P:
        row={k:1 for k in zip(p,p[1:])}
        while row:
            k=min(row)
            if k not in piv:
                piv[k]={j:(x*row[k])%3 for j,x in row.items()}
                break
            m=row[k]
            for q,x in piv[k].items():
                row[q]=(row.get(q,0)-m*x)%3
                if not row[q]:del row[q]
    return len(piv)
for i,p in enumerate(paths):
    if len(p)>=2:print(i,len(p),rank(p),'/'.join('.'.join(map(str,u)) for u in p))
print('max paths',max(map(len,paths)),'max rank',max(map(rank,paths)))
