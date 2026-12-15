"""Search only. Derive an integer test input for the shared-path challenge."""
from shared import get,phase,covers
import numpy as np,json,gzip
from scipy.linalg import solve_triangular
n,k,C=json.load(gzip.open('case1024_68.json.gz'))
p,r=get(4,n,0)
p=np.round(p,7)
A=covers(r)
T=phase(p)
def paths(t):
    return solve_triangular(np.eye(n)-A*np.exp(1j*t),np.eye(n))
P=paths(T)/np.maximum(1,paths(0).real)
L=np.zeros((len(C),2,n,2),complex)
for i,(j,a,fields) in enumerate(C):
    for u,(d,Z) in zip([1,1j],fields):
        L[i][:,a,:]+=u*(np.asarray(Z,float)/d).reshape(2,2,-1).transpose(0,2,1)*P[a,j][None,:,None]
v=np.linalg.svd(L.reshape(-1,2*n),full_matrices=False)[2][0].conj()
np.savetxt('direction.txt',np.rint(np.column_stack([v.real,v.imag])*10**7),fmt='%d')
