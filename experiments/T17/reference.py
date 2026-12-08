"""Timed propagation in an explicit 240-state position × material × Z-register basis."""
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply


def timed(upper,lower,abc,marked):
    n=240
    # Chain first, upper and lower arms, reunion and launch. Bit marks independent sectors only when disabled.
    launch,port=39,38
    h=np.zeros((n,n))
    def idx(pos,j,z):
        return 40*(2*j+z)+pos
    def pair(i,j,g):
        h[i,j]+=g;h[j,i]+=g
    def spatial(p,q,g,flip=False):
        for z in (0,1):
            for j in (0,1,2):
                pair(idx(p,j,z),idx(q,j,z^int(flip)),-g)
    for arm,(word,first) in enumerate(((upper,32),(lower,35))):
        previous=launch
        for pos,label in enumerate(word,first):
            spatial(previous,pos,abc[arm] if pos==first else 1, marked and arm==0 and pos==first)
            if label in ('A','B'):
                for z in (0,1):
                    pair(idx(pos,0,z),idx(pos,1 if label=='A' else 2,z),2/3 if label=='A' else 1.)
            previous=pos
        spatial(previous,port,abc[2] if arm==0 else 1)
    for u,v in zip([port]+list(range(31)),range(32)):
        spatial(u,v,1)
    k=-1j*h
    for z in (0,1):
        for j in (0,1,2):
            y=np.arange(32)+idx(0,j,z)
            k[y,y]-=.25
    start=idx(launch,0,0);e=np.eye(n)[:,start]
    sp=csr_matrix(k)
    cov=np.zeros_like(k)
    nodes,weights=np.polynomial.legendre.leggauss(16)
    for node,weight in zip(nodes,weights):
        psi=expm_multiply(sp*((node+1)/2),e)
        cov+=(weight/2)*np.outer(psi,psi.conj())
    step=expm(k)
    for _ in range(16):
        cov+=step@cov@step.conj().T
        step=step@step
    matrices={}
    for name,cells in [('near',range(2)),('far',range(2,32))]:
        for z in (0,1):
            d=np.zeros((3,3),complex)
            for pos in cells:
                inds=[idx(pos,j,z) for j in range(3)]
                d+=.5*cov[np.ix_(inds,inds)]
            matrices[name,z]=d
    return matrices,np.linalg.norm(step[:,start])**2
