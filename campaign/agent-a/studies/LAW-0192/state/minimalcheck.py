"""Rebuild each flagged matrix element and count using integer predecessor sets."""
from shared import get
from pathlib import Path
from z3 import SolverFor, Reals,unsat
import numpy as np
lines=Path('minimal.log').read_text().splitlines()
for n,line in zip((128,256,512,1024),lines,strict=True):
    N,m,count,v,j,k,w=map(int,line.split())
    assert n==N and w
    p=np.rint(get(4,n,0)[0]*10**7).astype('int64')
    t=p[:,0]
    T=t-t[:,None]
    R=(T>0)&(T*T>sum((x-x[:,None])**2 for x in p.T[1:]))
    past=[set(np.where(col)[0]) for col in R.T]
    future=[set(np.where(row)[0]) for row in R]
    L=[{h for h in row if not past[h]&row} for row in future]
    adj=[set(row) for row in L]
    for i,row in enumerate(L):
        for h in row:adj[h].add(i)
    def A(i,h):return int(h in L[i])-int(i in L[h])
    def entry(v,j,k):
        # (A P D A - A D P A) at row j, column k
        return sum(A(j,v)*A(h,k)-A(j,h)*A(v,k) for h in adj[v])
    assert entry(v,j,k)==-w
    J={i for i in range(n) if past[i] and future[i]}
    assert v in J and len(J)==m
    def fails(i):
        j=min(adj[i])
        b={k:sum(A(k,h) for h in adj[i]&adj[k]) for k in set.union(*(adj[h] for h in adj[i]))}
        return any(A(j,i)*b.get(k,0)!=A(k,i)*b.get(j,0) for k in b.keys()|adj[i])
    assert count==sum(map(fails,J))
    print(n,'interior failures',count,'of',m)
x,y,z,w,t=Reals('x y z w t')
s=SolverFor('QF_NRA')
s.add(x*(w+t*y)-y*(z+t*x)!=x*w-y*z)
assert s.check()==unsat
print('diagonal contact cancellation',s.check())
