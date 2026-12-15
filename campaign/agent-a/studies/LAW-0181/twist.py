import numpy as np
from square import blocks
rng=np.random.default_rng(181395)
for N in (2,3,4,7):
    for name in ('zero','uniform','local'):
        V=np.zeros((N,4))
        if name=='uniform':V[:]=.27
        if name=='local':V=rng.uniform(-np.pi,np.pi,V.shape)
        angles=rng.uniform(-np.pi,np.pi,N)
        for sign in (1,-1):
            A=np.zeros((8*N,8*N),complex)
            P=np.eye(8)
            f=1
            ref=1
            for j,t in enumerate(angles):
                B,C,Q=blocks(t,sign)
                s=8*j
                n=(s+8)%(8*N)
                A[s:s+8,s:s+8]=np.block([[B,C],[-C.conj().T,B]])
                U=np.diag(np.exp(1j*V[j]))
                Z=(1 if n==0 else -1)*U
                A[n:n+4,s:s+4]=Z
                A[s+4:s+8,n+4:n+8]=Z.conj().T
                P=np.kron(np.eye(2),U)@Q@P
                f*=np.linalg.det(B)
                ref*=np.linalg.det(U)
            bare=f*np.linalg.det(np.eye(8)+P)/np.linalg.det(A)
            assert abs(bare/ref-1)<1e-9
            if name=='uniform':assert abs(bare-1)>.1
            print(N,name,sign,'corrected pass omitted mismatch %.9f'%abs(1-bare))
