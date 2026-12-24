# copy of campaign/agent-a/studies/LAW-0473/hierarchy.py (PR #1004)
"""All-subset two-way termination, averaged over separate word complements."""
from itertools import product,combinations_with_replacement
from math import comb,factorial,lcm,prod
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def comps(n,k):
    if k==1: yield (n,);return
    for i in range(n+1):
        for t in comps(n-i,k-1):yield (i,)+t
def mult(t):return factorial(sum(t))//prod(factorial(i) for i in t)
@lru_cache(None)
def poly(n,j):
    # j negative signs
    return [sum((-1)**b*comb(j,b)*comb(n-j,k-b) for b in range(k+1) if b<=k) for k in range(n+1)]
def mat(n):
    cols={}
    def num(label):
        return cols.setdefault(label,len(cols))
    rows=set()
    norm={};mean={};obs={}
    for h in comps(n,4):
        z=h[0];f=h[1:]
        first=num((0,z,*sorted(f)))
        norm[first]=norm.get(first,0)+mult(h)
        mean[first]=mean.get(first,0)+mult(h)*z
        if list(f)!=sorted(f):continue
        for neg in product(*(range(x+1) for x in f)):
            for t in comps(z,4):
                row={first:1}
                for i in range(3):
                    others=sorted([f[j] for j in range(3) if j!=i])
                    for k,q in enumerate(poly(f[i],neg[i])):
                        for l,r in enumerate(poly(z,t[0]+t[i+1])):
                            if k+l and q*r:
                                idx=num((k+l,z-l,f[i]-k,*others))
                                row[idx]=row.get(idx,0)+q*r
                rows.add(tuple(sorted((i,v) for i,v in row.items() if v)))
    for h in comps(n-1,4):
        idx=num((1,h[0],h[1],*sorted(h[2:])))
        obs[idx]=obs.get(idx,0)+mult(h)
    T=sorted(rows)
    def vector(x):return [x.get(i,0) for i in range(len(cols))]
    D=np.array([vector(x) for x in (norm,mean,obs)],dtype=np.int64)
    rr,cc,v=zip(*((i,j,k) for i,row in enumerate(T) for j,k in row))
    return csr_matrix((v,(rr,cc)),shape=(len(T),len(cols))),D
def verify(n):
    from pathlib import Path
    A,D=mat(n)
    den,*pairs=Path('bound%d.cert'%n).read_text().split()
    den=int(den)
    assert den>0
    b=3*(2*n-1)*n*D[2]+n*D[0]+(2*n-3)*D[1]
    total=[0]*A.shape[1]
    for term in pairs:
        ix,x=map(int,term.split('='))
        assert 0<=ix<A.shape[0] and x>0
        for j in range(A.indptr[ix],A.indptr[ix+1]):
            total[A.indices[j]]+=x*int(A.data[j])
    assert total==[den*int(t) for t in b]
    lam=F(n-1,2*n-1)
    assert lam/2+(1-lam)*F(1,4*n)==F(1,4)
    predicted=lam*F(2,3)+(1-lam)*(F(1,n)+(1-F(1,n))*F(2,3))
    upper=F(1,2)+2*(n+(2*n-3)*F(n,4))/(3*n*(2*n-1))
    assert predicted==upper==F(4*n-1,3*(2*n-1))
    print('N',n,'rows',A.shape[0],'unknowns',A.shape[1],'dual weights',len(pairs),'optimal',predicted)
if __name__=='__main__':
    for n in range(1,9):verify(n)
