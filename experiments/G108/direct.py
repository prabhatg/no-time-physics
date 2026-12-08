"""Relative block assembled by projecting explicit local hops of either constituent."""
import numpy as np
def block(L,J,U,K=0):
    mat=np.zeros((L,L),complex)
    # |d> is the uniform translation sum of |x,y> with d=x-y.
    for d in range(L):
        for particle in (-1,1):
            for leg in (-1,1):
                mat[(d+particle*leg)%L,d]+=-J*np.exp(1j*leg*K/2)
    mat[0,0]-=U
    return mat
def prepare(L,J,U,K=0):
    e,v=np.linalg.eigh(block(L,J,U,K))
    v0=v[:,0]
    v0*=np.exp(-1j*np.angle(v0[0]))
    return e[0],v0
