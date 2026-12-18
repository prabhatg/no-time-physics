"""Exploratory finite-state comparison. Same order, same commutator, different covariance."""
import numpy as np
from math import pi,sqrt
from histories import tail,P0,P1,D
from scipy.linalg import solve_triangular
def trial(i,r):
    rng=np.random.default_rng(303100+i)
    n=rng.poisson(128)
    a=rng.random(n)**.25
    t=(1-a)*rng.choice([-1.,1.],n)
    v=rng.standard_normal((n,3))
    v*=((a*rng.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
    u=np.argsort(t);t=t[u];v=v[u]
    dt=t[:,None]-t
    R=((dt>0)&(dt**2>np.sum((v[:,None,:]-v[None,:,:])**2,axis=2))).astype(int)
    j=R@R
    f=tail((24*np.arange(n)/pi)**.25/r)
    f[0]=P0*r*r/(2*pi*sqrt(6))-P1/(8*pi)
    B=R*f[j]/r**4-np.eye(n)/D
    G=solve_triangular(-B,np.eye(n),lower=True)
    Q=1j*(G-G.T)
    s,V=np.linalg.eigh(Q)
    W=(V*np.maximum(s,0))@V.conj().T
    assert np.max(abs(G@B+np.eye(n)))<1e-10
    assert np.max(abs(W-W.T-Q))<1e-10 and np.linalg.eigvalsh(W).min()>-1e-10
    # match uniform integrated covariance, add independent fluctuations orthogonal to it
    W2=W+.01*(np.eye(n)-np.ones((n,n))/n)
    assert abs((W2-W).sum())<1e-10
    def probe(u):
        u=u/np.linalg.norm(u)
        return [(u@T@u).real for T in [W,W2]]
    def change(u):
        u=u/np.linalg.norm(u)
        return float((u@W@u).real)
    return [n,s[-1],*probe(np.ones(n)),*probe(np.where(t>0,1.,-1)),*probe(np.where(v[:,0]>0,1.,-1)),change(t<-.15)]
for r in [1.5,4]:
    results=[trial(i,r) for i in range(32)]
    for i,row in enumerate(results):print(r,i,*['%.7g'%v for v in row])
    print('mean',r,*['%.7g'%v for v in np.mean(results,axis=0)])
