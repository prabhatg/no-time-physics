"""Two vertex-touching SU(2) square loops linked by a local magnetic-energy product."""
import numpy as np
from scipy.linalg import expm
ID="G189"
CASES=[(n,c) for n in (4,7,10) for c in ("coupled","open")]
NAMES=("left_excited","right_excited","both_excited")
def worlds():return ("standard",)
def build(n,theta,case,world="standard",cut=0):
    dim=6 if cut==0 else int(cut)
    j=np.arange(dim)/2
    K=np.diag(4*j*(j+1))
    W=np.eye(dim,k=1)+np.eye(dim,k=-1)
    I=np.eye(dim)
    left,right=np.kron(W,I),np.kron(I,W)
    base=.09*np.kron(K,I)+.11*np.kron(I,K)-.15*left
    if case=="coupled":base-=.27*left@right
    u={s:expm(-1j*(base-s*.86*theta*left)) for s in (-1,1)}
    v=np.zeros(dim*dim,complex)
    v[0]=1
    return v,[u]*n
def decode(rho,n,case):
    dim=int(np.sqrt(len(rho)))
    pop=np.diag(rho).real.reshape((dim,dim))
    return dict(zip(NAMES,(pop[1:,:].sum(),pop[:,1:].sum(),pop[1:,1:].sum())))
