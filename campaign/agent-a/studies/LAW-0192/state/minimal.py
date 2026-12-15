import numpy as np
from scipy.sparse import csr_matrix
from shared import get,covers
for N in (128,256,512,1024):
    _,R=get(4,N,0)
    C=covers(R).astype('int64')
    A=C-C.T
    D=C+C.T
    B=(csr_matrix(A)@csr_matrix(D)).toarray()
    rejected=0
    inside=0
    record=None
    for v in range(N):
        if not (C[v].any() and C[:,v].any()):continue
        inside+=1
        a,b=A[:,v],B[:,v]
        j=np.flatnonzero(a)[0]
        z=a[j]*b-a*b[j]
        if z.any():
            rejected+=1
            k=np.flatnonzero(z)[0]
            if record is None:record=(v,j,k,z[k])
    print(N,inside,rejected,*record)
