"""Independent finite momentum Clifford check with a transverse probe.
Float64 complex arithmetic. Checks the actual vertices before integration."""
import numpy as np
from functools import reduce
from itertools import product
I=np.eye(2)
g=np.array([reduce(np.kron,[np.diag([1,-1])]*i+[q]+[I]*(3-i)) for i in range(4)
   for q in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]))])
def X(p):
    return np.einsum('i,ijk->jk',np.stack([np.sin(p),1-np.cos(p)],1).ravel(),g)
def H(p):return 2*sum(1-np.cos(p))
def V(p):
    return np.cos(p)[:,None,None]*g[::2]+np.sin(p)[:,None,None]*g[1::2]
def tr(m):return np.trace(m)/16
for P in [.01,.25,1.]:
    p=np.array([P,2j*np.arcsinh(np.sin(P/2)),0,0])
    assert abs(H(p))<1e-14
    for kk in product([-.72,1.12,2.1],repeat=4):
        k=np.array(kk)
        u=X(p); v=X(k+p); w=X(k)
        A=V(p+k/2)
        assert np.max(abs(np.einsum('i,ijk->jk',2*np.sin(k/2),A)-v+u))<1e-14
        rainbow=-sum(a@v@a for a in A)
        assert np.max(abs(rainbow-(3*v+u-X(k+2*p))))<1e-13
        assert abs(2*tr(u@rainbow)-(4*H(k+p)-3*H(k)-H(k+2*p)))<1e-12
        # Longitudinal term between null vectors
        assert abs(tr(u@(v-u)@v@(v-u))-H(k+p)*tr(u@v))<1e-12
        b=V(k+p/2)[2]
        assert abs(tr(b@w@b@v)-(2*np.sin(k[2])**2-(H(k)+H(k+p))/2))<1e-13
    print('P',P,'81 Ward, rainbow, longitudinal and transverse identities passed')
