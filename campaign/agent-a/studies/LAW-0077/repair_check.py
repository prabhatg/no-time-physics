import sys
from pathlib import Path
import numpy as np
from exact import reduce,product,p
from predict import lattice

root=Path(sys.argv[1])
proposed=np.load(root/'repair.npz')
ref=np.load(root/'repair-reference.npz')
for x in (5,8,12):
    M=ref[str(x)]
    A,S,m,n=product(M,x,2,64)
    X=np.r_[0:m,m+n:2*m+n]
    Y=np.r_[m:m+n,2*m+n:3*m+n]
    F=32*(S-S.T)%p
    assert not F[np.ix_(X,X)].any() and not F[np.ix_(Y,Y)].any()
    K=F[np.ix_(X,Y)]
    B=A[np.ix_(X,Y)]
    d=len(Y)
    rank,T=reduce(np.hstack((K,B)))
    assert rank==d and np.array_equal(T[:d,:d],np.eye(d))
    Ly=T[:d,d:].T
    assert not ((K@Ly.T-B)%p).any()
    assert reduce(Ly)[0]==d
    coords=np.r_[np.tile(np.arange(x),2),np.tile(np.arange(x),3),
                 np.tile(np.arange(x+1),2)]
    assert len(coords)==d
    cross=(coords[:,None]==0)&(coords[None,:]==x-1)&(Ly!=0)
    hits=np.argwhere(cross)
    _,S0,*_=lattice(x,2,0,64)
    L=np.eye(len(M))
    L[np.ix_(Y,Y)]=proposed[str(x)]
    err=np.linalg.norm(L@(32*(S0-S0.T))@L.T-M,2)
    assert err<1e-10
    pair='none'
    if len(hits):
        i,j=hits[0]
        pair=f'{i} {j} {Ly[i,j]}'
    print(x,rank,len(hits),pair,err)
