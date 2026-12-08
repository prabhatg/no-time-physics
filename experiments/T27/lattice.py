"""Conventional outgoing-boundary Schrödinger solve at the packet wave numbers."""
import numpy as np
from common import mask


def fields(case,k,offset=0.,derivative=False):
    z=np.exp(1j*k);e=-2*np.cos(k)
    d=len(case.potential)
    g=np.zeros((len(k),d,d),dtype=complex)
    indices=np.arange(d);g[:,indices,indices]=e[:,None]-np.array(case.potential)-offset*mask(case)
    g[:,0,0]+=z;g[:,-1,-1]+=z
    g[:,indices[:-1],indices[1:]]=1.;g[:,indices[1:],indices[:-1]]=1.
    b=np.zeros((len(k),d,1),complex);b[:,0,0]=z-1/z
    psi=np.linalg.solve(g,b)[:,:,0]
    result=(psi[:,0]-1,psi[:,-1],psi)
    if derivative:
        derivative_rhs=(psi*mask(case))[:,:,None]
        ds=np.linalg.solve(g,derivative_rhs)[:,:,0]
        return result,(ds[:,0],ds[:,-1])
    return result
