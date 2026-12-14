"""New arrays. Freeze the floating proposal, verify separately over a finite field."""
import sys
import numpy as np
from predict import lattice

out={}
for x in [5,8,12]:
    A,S,_,_,m,n,_=lattice(x,2,0,64)
    X=np.r_[0:m,m+n:2*m+n]
    Y=np.r_[m:m+n,2*m+n:3*m+n]
    F=32*(S-S.T)
    Lt=np.linalg.lstsq(F[np.ix_(X,Y)],A[np.ix_(X,Y)],rcond=None)[0]
    out[str(x)]=Lt.T
np.savez_compressed(sys.argv[1],**out)
