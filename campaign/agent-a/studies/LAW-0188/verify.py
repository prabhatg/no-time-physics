"""Check the combinatorics without the matching or peeling code."""
from shared import get
import numpy as np
from z3 import *
seen=set()
data=np.loadtxt('charged.dat')
for line in open('witness.dat'):
    d,n,r,k,*p=map(int,line.split())
    assert (d,n,r) not in seen and len(p)==len(set(p))==2*k and min(p)>=0 and max(p)<n
    seen.add((d,n,r))
    P,_=get(d,n,r)
    den=max(x.as_integer_ratio()[1] for x in P.flat)
    X=np.array([[int(x*den) for x in row] for row in P],dtype=object)
    a,b=p[:k],p[k:]
    def related(i):
        delta=X-X[i]
        return (delta[:,0]**2 > np.sum(delta[:,1:]**2,axis=1))
    for t,i in enumerate(a):
        j=b[t]
        q=related(i)
        assert not q[a].any() and not q[b[:t]].any() and q[j]
        lo,hi=sorted((X[i,0],X[j,0]))
        assert not (q&related(j)&(X[:,0]>lo)&(X[:,0]<hi)).any()
    ranks=data[(data[:,0]==d)&(data[:,1]==n)&(data[:,2]==r),4].astype(int)
    for cap in ranks:
        lost=Int('lost')
        s=Solver()
        s.add(lost>=0,2*(k-lost)<=int(cap),lost<k-int(cap)//2)
        assert s.check()==unsat
    print(d,n,r,'lower',2*k,'caps',*ranks,'minimum lost',*np.maximum(0,k-ranks//2))
assert len(seen)==72
print('Verified all 72 exact binary-coordinate triangular witnesses')
