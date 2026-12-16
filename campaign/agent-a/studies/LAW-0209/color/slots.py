from collections import Counter
from fractions import Fraction as F
import numpy as np
from common import intervals
from sprinkle import paired
from flint import arb as A,ctx
ctx.prec=160
rescue=[[0,20,104],[0,34,104],[0,6,18,104],[0,6,39,104],[0,11,50,104],[0,11,59,104]]
rows={}
for line in open('flow.log'):
    v=line.split()
    if v[0]=='original' or (v[0]=='rescue' and v[3]=='vertex'):
        n,r=int(v[1]),int(v[2])
        rows[n,r]=[list(map(int,x.split('.'))) for x in v[-1].split('/')]
assert len(rows)==132
total=Counter()
for (n,r),P in rows.items():
    if (n,r)==(128,12015):P=rescue
    assert len(P)==6 and {p[0] for p in P}=={0} and len({p[-1] for p in P})==1
    assert len({p[-2] for p in P})==6
    edges=Counter(e for p in P for e in zip(p,p[1:]))
    if P==rescue:
        _,R,_,_=paired(4,n,r)
        L=R&(intervals(R)==0)
        assert all(L[u,v] for u,v in edges)
    assert max(edges.values())<=2
    assert all(len(p) in [3,4] for p in P)
    # The last hop of every path enters the common sink, with identity matrix
    # on those six incidence columns. Fixed initial link phases never matter.
    for i,p in enumerate(P):
        for j,q in enumerate(P):
            assert ((p[-2],p[-1]) in list(zip(q,q[1:])))==(i==j)
    if r:total[sum(edges.values()),max(edges.values())]+=1
print('heldout counts by (carrier-hops,max slots)',sorted(total.items()))
for bias in [1,2]:
    K=5+bias*bias
    a=A(K).sqrt()
    assert a*101/400<A.pi()/2 and a<6
    z=(a*99/400).cos()**24
    assert 100*z<1
    w=F(29,32)
    M=w*w+(w-w*w)*F(bias*bias+1,K)
    p=F(2+bias*bias,K);q=F(3,K)
    ratio=(1+(1/w-1)*(p+q))/((1+(1/w-1)*p)*(1+(1/w-1)*q))
    print('bias',bias,'timeout upper ticks 1e-12',int((z*10**12).ceil().unique_fmpz()),'M',M,'six ratio',ratio)
