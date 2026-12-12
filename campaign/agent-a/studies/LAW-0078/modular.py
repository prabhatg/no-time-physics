"""Post-score independent modular recomputation of gate product, rank and defect."""
import sys,json
from pathlib import Path
import numpy as np

p=1000003
assert all(p%i for i in range(2,1001))

def reduce(M):
    a=M.copy()%p
    rows,cols=a.shape
    pivot=0
    for col in range(cols):
        choices=np.flatnonzero(a[pivot:,col])
        if not len(choices):
            continue
        q=pivot+choices[0]
        a[[pivot,q]]=a[[q,pivot]]
        a[pivot]=a[pivot]*pow(int(a[pivot,col]),-1,p)%p
        factors=a[:,col].copy()
        factors[pivot]=0
        a=(a-factors[:,None]*a[pivot])%p
        pivot+=1
        if pivot==rows:
            break
    return pivot,a

def product(M,x,y,den):
    n=x*y
    N=len(M)
    m=(N-n)//3
    four=np.rint(4*M).astype(np.int64)
    assert np.array_equal(four,4*M)
    A=(four*pow(4,-1,p))%p
    I=np.eye(N,dtype=np.int64)
    S=I.copy()
    subsets=[range(2*m+n,N)]+[[m+b for b in range(n) if (b%x+b//x)%2==k] for k in (0,1)]
    for l in (0,1,2,1,0):
        K=np.zeros_like(A)
        ids=list(subsets[l])
        K[ids]=A[ids]
        K[:,ids]=A[:,ids]
        scale=den*(2 if l==2 else 4)
        rank,R=reduce(np.hstack((scale*I-K,((scale*I+K)@S)%p)))
        assert rank==N and np.array_equal(R[:,:N],I)
        S=R[:,N:]
    return A,S,m,n
