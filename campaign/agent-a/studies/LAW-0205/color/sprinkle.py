"""Paired random diamond generator. Codes 0..5 = calibration,S,M,C,E,H."""
import numpy as np
from common import sample,relation

def paired(d,n,r,mode='poisson'):
    assert mode in ('fixed','poisson') and n%16==0
    P,R=sample(d,n,188000+r,'fixed')
    perm=np.random.default_rng([203,n,r]).permutation(n)
    a=np.empty(n,dtype=np.int64)
    a[perm]=np.repeat(np.arange(6),np.array([1,1,1,1,2,2])*(n//8))
    rng=np.random.default_rng([204,d,n,r])
    N=int(rng.poisson(n)) if mode=='poisson' else n
    if N<n:
        keep=np.sort(rng.choice(n,size=N,replace=False))
        p=perm[np.isin(perm,keep)]
        return P[keep],R[np.ix_(keep,keep)],a[keep],np.searchsorted(keep,p)
    if N==n:return P,R,a,perm
    # Supplement positions sampled iid before sorting. Randomly permute
    # their indices to select the calibration order independently of position.
    z=N-n
    s=rng.random(z)**(1/d)
    t=np.where(rng.random(z)<.5,s,2-s)
    u=rng.normal(size=(z,d-1))
    v=u*(s*rng.random(z)**(1/(d-1))/np.linalg.norm(u,axis=1))[:,None]
    P=np.vstack((P,np.column_stack([t,v])))
    a=np.r_[a,rng.choice(6,size=z,p=np.array([1,1,1,1,2,2])/8)]
    perm=np.r_[perm,n+rng.permutation(z)]
    o=P[:,0].argsort()
    P=P[o]
    return P,relation(P),a[o],o.argsort()[perm]

def draw(d,n,r,mode='poisson'):
    return paired(d,n,r,mode)[:3]
