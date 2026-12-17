"""Generate an approximate fourth root. The checker never trusts the eigensolve."""
from shared import get,covers,phase
import numpy as np,sys
p,r=get(4,1024,0)
G=covers(r)*np.exp(1j*phase(np.round(p,7)))
K=1j*(G-G.conj().T)
s,U=np.linalg.eigh(K)
Q=(U*np.sqrt(abs(s)))@U.conj().T
np.save(sys.argv[1],np.rint(np.stack((Q.real,Q.imag))*10**15).astype('int64'))
