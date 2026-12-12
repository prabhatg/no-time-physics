"""Evaluator only. Assemble curl and divergence from endpoint differences."""
import sys
import numpy as np
from scipy.linalg import expm, eigh

def difference(n):
    return np.eye(n,n+1) - np.eye(n,n+1,k=1)

def reference(nx,ny,h):
    dx,dy=difference(nx),difference(ny)
    D=np.hstack((np.kron(np.eye(ny+1),dx.T),np.kron(dy.T,np.eye(nx+1))))
    C=np.hstack((np.kron(dy,np.eye(nx)),-np.kron(np.eye(ny),dx)))
    assert not (D@C.T).any()
    n,m=C.shape
    k=np.arange(m)
    g,v=[(np.ones(m),np.ones(m)),(np.full(m,.5),np.full(m,1.5)),
         ((2+k%3)/4,(4+(2*k+1)%5)/4)][h]
    # Bipartite field + polarization versus magnetic + current
    L=np.block([[C.T,-np.diag(g)],[np.zeros((m,n)),np.diag(v)]])
    u,s,vt=np.linalg.svd(L,full_matrices=False)
    assert s.min()>1e-6
    Z=np.zeros((2*m,2*m))
    A=np.block([[Z,L],[-L.T,np.zeros((n+m,n+m))]])
    cov=np.block([[(u*s)@u.T,Z[:,:n+m]],[Z[:n+m,:],(vt.T*s)@vt]])/2
    order=np.r_[0:m,2*m:2*m+n,m:2*m,2*m+n:3*m+n]
    A,cov=[a[order][:,order] for a in (A,cov)]
    d,V=eigh(1j*A)
    out={'A':A,'D':D}
    for r,t in enumerate([0,.5,1,2]):
        R=expm(t*A)
        assert np.linalg.norm(R-(V*np.exp(-1j*t*d))@V.conj().T)<1e-10
        X=R[:,2*m+n]
        out.update({f'x{r}':X,f'q{r}':-D@(g*X[m+n:2*m+n]/v),
                    f'c{r}':R@cov,f'k{r}':R@A})
    return out

if __name__=='__main__':
    data={}
    for nx,ny in [(2,2),(3,2),(3,3),(4,3)]:
        for h in range(3):
            for key,val in reference(nx,ny,h).items():
                data[f'{nx}{ny}{h}_{key}']=val
    np.savez_compressed(sys.argv[1],**data)
