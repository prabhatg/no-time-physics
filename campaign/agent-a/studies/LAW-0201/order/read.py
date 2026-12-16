"""Passive click records. Draws numerical. Population geometry and order constraints exact."""
import numpy as np
from shared import get,covers
from geometry import geometry
from scipy.sparse import csr_matrix
from z3 import SolverFor, Reals, unsat
N=300000000
rng=np.random.default_rng(200401)
def gate(a,b):
    return int(b>0 and 162*b*b<=100*a*a<=242*b*b)
def heights(R,idx):
    H=np.zeros(len(R),int)
    for i in sorted(idx):
        H[i]=1+H[R[:,i]].max(initial=0)
    return H
def path_test(C):
    # Enumerate lengths 2,3 using integer sparse arithmetic, retain one contradictory pair
    c=csr_matrix(C,dtype=np.int32)
    c2=c@c
    c3=c2@c
    both=c2.multiply(c3)
    if not both.nnz:return None
    i,j=next(zip(*both.nonzero()))
    a=np.flatnonzero(C[i]&C[:,j])[0]
    b=np.flatnonzero(C[i]&(c2[:,j].toarray().ravel()>0))[0]
    e=np.flatnonzero(C[b]&C[:,j])[0]
    assert C[i,a] and C[a,j] and C[i,b] and C[b,e] and C[e,j]
    return list(map(int,[i,a,j,b,e]))
def simulate(C):
    # One packet per trial. At flat links every path has the same endpoint phase.
    # Matrix lower triangle, source column i.
    n=len(C)
    T=np.eye(n)
    for j in range(n):T[j]+=T[C[:,j]].sum(axis=0)*(3/5120)
    P=T.T**2*(16/25)
    assert P.sum(1).max()<1
    v=np.array([rng.multinomial(N,np.r_[row,1-row.sum()]) for row in P])
    assert np.all(v.sum(1)==N)
    estimate=v[:,:n]>=16
    np.fill_diagonal(estimate,False)
    print('source, cover minimum, other maximum, no tapped click, errors',
      int(v[:,:n].trace()),int(v[:,:n][C].min()),int(v[:,:n][~C & ~np.eye(n,dtype=bool)].max()),
      int(v[:,n].sum()),int(np.sum(C!=estimate)))
    return estimate
def closure(C):
    # Treat names as labels only. No index ordering needed.
    n=len(C)
    R=C.copy()
    for i in range(n):
        R[R[:,i]]|=R[i]
    return R
print('d n, max delay, intervals D=8 mod 8, D=16 mod 16, short and long paths, mask heights')
scores=np.zeros((2,3),int)
for d in [2,4]:
    for n in [128,256,512,1024]:
        _,R=get(d,n,0)
        C=covers(R)
        assert C.sum(0).max()<=138
        h=heights(C,range(n))
        D=h[None,:]-h[:,None]
        assert np.all(D[R]>=1)
        path=path_test(C)
        assert path and np.any(D[C]==1)
        if path:
            s=SolverFor('QF_LRA')
            i,a,j,b,e=Reals('i a j b e')
            for x,y in [(i,a),(a,j),(i,b),(b,e),(e,j)]:s.add(y==x+1)
            assert s.check()==unsat
        H=[int(heights(R,m).max()) for m in geometry(d,n)]
        print(d,n,int(D[R].max()),*[int(np.sum(D[R]%r==0)) for r in [8,16]],path,H)
        for k,t in enumerate(H[1:3]):
            u,v=gate(H[0],t),gate(t,H[3])
            scores[k]+=[u,v,u*v]
        observed=simulate(C)
        RR=closure(observed)
        assert np.array_equal(RR,R)
print('duration distance joint',scores.tolist())
