"""Check directed paths and Rayleigh violation independently with rigorous balls."""
import numpy as np,gzip,json
from flint import acb,arb,fmpq,ctx
from shared import get
ctx.prec=112
n,k,C=json.load(gzip.open('case1024_68.json.gz'))
assert (n,k)==(1024,68)
p,r=get(4,n,0)
P=np.rint(p*10**7).astype(np.int64).tolist()
v=[tuple(map(int,row.split())) for row in open('direction.txt')]
assert len(v)==2*n
norm=sum(x*x+y*y for x,y in v)
vec=[acb(x,y) for x,y in v]
# Dynamic program over the final cover. A pure gauge factors from each summand.
parents=[[] for i in P]
for i,j in zip(*np.where(r)):
    if np.any(r[i]&r[:,j]):continue
    t,x=P[i][:2];u,y=P[j][:2]
    parents[j].append((i,acb(0,fmpq(13*(t*y-u*x),20*10**14)).exp()))
out=arb(0)
for j,a,fields in C:
    assert a==np.flatnonzero(r[:,j]).tolist()
    weight={j:acb(1)}
    count={j:1}
    for b in [j]+a[::-1]:
        for i,z in parents[b]:
            count[i]=count.get(i,0)+count[b]
            weight[i]=weight.get(i,0)+weight[b]*z
    for s in range(2):
        val=acb(0)
        for l,i in enumerate(a):
            tx=weight[i]/count[i]
            for q in range(2):
                x,y=[fmpq(V[2*s+q][l],d) for d,V in fields]
                val+=acb(x,y)*tx*vec[2*i+q]
        out+=val.real**2+val.imag**2
assert 1000*out>1005*norm and 1000*out<1007*norm
print('squared response / input strictly between 1005/1000 and 1007/1000')
