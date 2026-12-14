"""Post-score checks of the measured dynamics and its distinct energy."""
import sys
import numpy as np
from pathlib import Path
from local_predict import indices
from predict import lattice
from exact import product,p
root=Path(sys.argv[1])
file=np.load(root/'new.npz')
ref=np.load(root/'new-ref.npz')
from local_predict import construct
for tag in sorted(set(k.split('_')[0] for k in file.files)):
    x,y,h=map(int,tag)
    X,Y,groups,coords=indices(x,y)
    A,S,G,*_=lattice(x,y,h,64)
    F=32*(S-S.T)
    L=np.eye(len(S))
    R=L.copy()
    L[np.ix_(Y,Y)]=file[tag+'_L']
    R[np.ix_(Y,Y)]=file[tag+'_R']
    T=L@S@R
    E=R.T@R
    M=np.hstack([L,-L@F/2])
    residual=max(np.linalg.norm(m,2) for m in
        (T.T@E@T-E,T@A@T.T-A,G@T-G,
         T@M-np.hstack([L@S,-L@F@S/2])))
    assert residual<1e-10
    # Proof of nonconservation of bare norm by a nonzero rational residue
    a,s,_,_=product(ref[tag+'_A'],x,y,64)
    l,r=construct(a[np.ix_(X,Y)],groups,p)
    ll=np.eye(len(S),dtype=np.int64)
    rr=ll.copy()
    ll[np.ix_(Y,Y)]=l
    rr[np.ix_(Y,Y)]=r
    t=(((ll@s)%p)@rr)%p
    I=np.eye(len(S),dtype=np.int64)
    e=(rr.T@rr)%p
    assert not ((((t.T@e)%p)@t-e)%p).any()
    assert not ((((t@a)%p)@t.T-a)%p).any()
    bare=(t.T@t-I)%p
    i,j=np.argwhere(bare!=0)[0]
    print(tag,residual,np.linalg.norm(T.T@T-np.eye(len(T)),2),i,j,bare[i,j])
