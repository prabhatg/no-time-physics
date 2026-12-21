"""Two integration orders, independent simulation and simultaneous bounds."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import sqrt,log,pi
ns=list(range(1,17))+[32,64]
N=131072
def integrate(n):
    x,w=leggauss(n)
    # t=e^l, u=min(1,1/sqrt(t)), X=u*r
    ell=np.concatenate([2*x+i for i in range(-22,27,4)])
    dw=np.tile(2*w,13)
    t=np.exp(ell[:,None])
    scale=np.minimum(1,t**(-.5))
    X=(x[None,:]+1)*25*scale
    weight=25*w[None,:]*scale*np.exp(-X-t*X*X)
    L=weight.sum(axis=1)
    der=(weight*t*X*X).sum(axis=1)
    assert np.max(L)<1.0000000001
    return np.array([32*np.dot(dw,(i*der*L**(i-1))**2) for i in ns])
a,b=integrate(80),integrate(144)
assert np.max(abs(a-b))<1e-7
assert abs(b[0]-8*(2-pi/2))<1e-8
rng=np.random.default_rng(371)
eps=8*sqrt(log(2*len(ns)/.01)/(2*N))
print('n integral refinement_abs_delta empirical lower upper side_of_6')
for n,v,w in zip(ns,a,b):
    q=rng.exponential(size=(2,N,n))
    S,T=np.sum(q*q,axis=2)
    emp=np.mean(32*(S/(S+T))*(T/(S+T)))
    print(n,'%.9f %.8f %.8f %.8f %.8f'%(w,abs(w-v),emp,emp-eps,emp+eps),int(emp-eps>6)-int(emp+eps<6))
    assert abs(emp-w)<=eps
print('first above 6',ns[np.where(b>6)[0][0]],'band halfwidth %.8f'%eps,'equal weights',32*.25)
