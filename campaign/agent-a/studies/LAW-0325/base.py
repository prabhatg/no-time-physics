from ring import *
from math import pi
from scipy.special import xlogy
def profile(u,v,a,k,sg):
    return 1+a*np.sin(pi*u)**2*np.sin(pi*v)**2*np.cos(2*pi*k*(u+sg*v))
def draw(rng,n,a,k):
    u=rng.random(n);v=rng.random(n)
    bad=rng.random(n)*(1+a)>profile(u,v,a,k,1)
    while bad.any():
        v[bad]=rng.random(bad.sum())
        z=rng.random(bad.sum())*(1+a)>profile(u[bad],v[bad],a,k,1)
        bad[bad]=z
    return u,v
def entropy(W,I,coef=1):
    z,Q=np.linalg.eigh(W-W.conj())
    ix=abs(z)>=coef*np.sqrt(sum(I))/(4*pi)
    if not ix.any():return 0.
    q=Q[:,ix]
    e=np.linalg.eigvals((q.conj().T@W@q)/z[ix,None])
    assert max(abs(e.imag))<1e-6
    return xlogy(e.real,abs(e.real)).sum()
