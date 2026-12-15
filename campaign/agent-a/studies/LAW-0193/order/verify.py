from krylov import ranktest
"""Independent verification of rational Ward witnesses. No floating inverse needed."""
from shared import get
from flint import nmod_mat
from fractions import Fraction as F
from math import comb
from itertools import product
from scipy.sparse import csr_matrix
import json,sys
import numpy as np
p=2000003
assert all(p%i for i in range(2,1416))
def reduce_frac(x):return (x.numerator*pow(x.denominator,-1,p))%p
def check(row,d,n):
    dd,nn,cycle,seed,trials=row
    assert (dd,nn)==(d,n) and n<=1024 and 2*n*p*p<2**53
    X,R=get(d,n,0)
    z=np.rint(X*10**7).astype('int64')
    T=z[:,0]-z[:,0,None]
    assert np.array_equal(R,(T>0)&(T*T>sum((u-u[:,None])**2 for u in z.T[1:])))
    k=(R.astype('float64')@R.astype('float64')).astype('int64')
    C=R&(k==0)
    I=R.any(0)&R.any(1)
    assert I[cycle].all() and len(set(cycle))==len(cycle)>=4
    assert C[cycle[0],cycle[1]]
    assert all(C[i,j] or C[j,i] for i,j in zip(cycle,cycle[1:]+cycle[:1]))
    # Count signed and total paths independently by final step.
    H=np.eye(n,dtype='int64');J=H.copy()
    for j in range(n):
        H[:,j]+=H[:,C[:,j]].sum(axis=1)
        J[:,j]+=J[:,C[:,j]].sum(axis=1)
        if j==cycle[1]:
            J[:,j]-=2*J[:,cycle[0]]
        H[:,j]%=p;J[:,j]%=p
    assert (H[R]!=0).all()
    counts=np.unique(H[R])
    inv={k:pow(int(k),-1,p) for k in counts}
    L=np.zeros_like(H)
    L[R]=(J[R]*np.array([inv[k] for k in H[R]]))%p
    assert L[cycle[0],cycle[1]]==p-1
    assert all(0<=x<p and type(x)==int for l in seed for x in l)
    V=np.array(seed,dtype='int64')
    assert V.shape==(n,4)
    print('history',d,n,int(I.sum()),'interior loop',*cycle,flush=True)
    for (f,g,checksum,suma,stamp),(a,b) in zip(trials,product([100,30,10,3],[0,1]),strict=True):
        assert (f,g)==(a,b)
        y=F(f,100)
        # Direct binomial probability average of the local rows.
        w=(2,-4,2) if d==2 else (1,-9,16,-8)
        tab=[reduce_frac(y*sum(w[j]*comb(i,j)*y**j*(1-y)**(i-j) for j in range(min(len(w),i+1)))) for i in range(k.max()+1)]
        B=(np.array(tab,dtype='int64')[k]*R*(L if g else 1)-np.eye(n,dtype='int64'))%p
        assert B.max()<p and (B[C]!=0).all() and (np.diag(B)==p-1).all()
        def solve(A,seq):
            W=np.zeros_like(V)
            S=csr_matrix(A)
            for i in seq:
                h=slice(S.indptr[i],S.indptr[i+1])
                W[i]=(S.data[h]@W[S.indices[h]]-V[i])%p
            assert np.array_equal(S@W%p,V)
            return W
        Q=(solve(B,range(n-1,-1,-1))-solve(B.T,range(n)))%p
        Y=((B+B.T)@Q)%p
        # Explicit wedge sum with diagonal included. It cancels in the wedge.
        total=0
        seen=np.zeros(n,bool)
        for i,j in product(range(4),repeat=2):
            minor=(Q[:,i]*Y[:,j]-Q[:,j]*Y[:,i])%p
            seen|=minor!=0
            total+=minor[I].sum()
        assert seen[I].all() and total==checksum and Q[I].sum()==suma
        # Rank of K equals rank of B^T-B. Rank(AK) >= rank(A)+rank(K)-n.
        def rank(X):
            return nmod_mat((X%p).tolist(),p).rank()
        v=np.flatnonzero(I)[I.sum()//2]
        if not g:
            h,h2=ranktest(B,v,stamp)
            assert n-h2<20
            print('hankel',d,n,f,g,v,h,h2,n-h2,flush=True)
        rk=rank(B.T-B)
        rd=rank((B+B.T)[I])
        leak=max(1,rk+rd-n)
        print('rank',d,n,f,g,rk,rd,leak,n-leak,flush=True)
for row,(d,n) in zip(json.load(open(sys.argv[1])),product([2,4],[128,256,512,1024]),strict=True):
    check(row,d,n)
