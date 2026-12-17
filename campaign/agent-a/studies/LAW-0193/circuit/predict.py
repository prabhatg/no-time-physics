"""Untrusted whole-matrix proposal."""
from shared import get,covers,phase
from common import intervals
import numpy as np
from scipy.linalg import solve_triangular
from math import comb
n=1024
X,R=get(4,n,0)
I=np.eye(n)
def inv(U):
    return solve_triangular(I-U,I,lower=False)
L=covers(R)
C=intervals(R)
e=.03
a=np.array([sum(b*comb(k,j)*e**(1+j)*(1-e)**(k-j) for j,b in enumerate([1,-9,16,-8]) if j<=k) for k in range(1+C.max())])
for f in (0,1.3):
    Z=inv(L*np.exp(1j*phase(np.round(X,7),f)))/np.maximum(inv(L),1)
    G=-inv(R*a[C]*Z)
    K=1j*(G-G.conj().T)
    W=(I+K/2)@(I+K/2)/2
    F=W*(W-K).conj()
    H=2*F.imag[np.ix_([108,119],[478,729])]
    D=H[0,0]*H[1,1]/(H[0,1]*H[1,0])
    print(f,*[format(v,'.11g') for v in [*H.flat,D,*F.real.diagonal()[[108,119,478,729]]]])
