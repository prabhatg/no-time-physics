"""Exploratory checks independent of clock units. Deterministic, no simulated data in the score."""
import numpy as np
from itertools import product
from math import log,sqrt,cos,sin,exp,pi,tan
from scipy.special import digamma,polygamma
from scipy.linalg import eigvals
from scipy.optimize import brentq
a=2.5/log(10)
ratio=72.30/69.52
print('mag lower gamma %.8g general %.8g'%(2*a*sqrt(log(ratio)),a*sqrt(12/5*log(ratio))))
print('population proxy SD=.086: ratio bound %.9g'%exp(5/12*(.086/a)**2))
# Illustrate an unrestricted tail. Choose the ordinary gain so E log G is exactly the target.
p=1.e-5
def high(u):return (1-(1-p)*u)/p
u=brentq(lambda u:(1-p)*log(u)+p*log(high(u))+2*log(ratio),.1,.9999)
print('tail p',p,'low %.9g high %.9g sd-mag %.9g'%(u,high(u),a*sqrt(p*(1-p))*log(high(u)/u)))
# One angular channel per branch for the paired normalized finite-sky law.
for j in (2,8,128,4096):
    b=digamma(6*j)-digamma(6)-log(j)
    v=polygamma(1,6)-polygamma(1,6*j)
    print('antipodal pairs',j,'ratio %.8g magSD %.8g'%(exp(b/2),a*sqrt(v)))
    assert b<=5*v/6
# Independently verify count statistics by direct characteristic decomposition of all short words
dirs=np.vstack([np.eye(3,dtype=int),-np.eye(3,dtype=int)])
for n in range(1,6):
    D=dirs[np.asarray(list(product(range(6),repeat=n)))].sum(axis=1)
    assert np.array_equal(D.T@D,np.eye(3,dtype=int)*(n*6**n//3))
    assert (np.abs(D).sum(axis=1)<=n).all()
    print('length words sites closed',n,len(D),len(np.unique(D,axis=0)),np.sum((D==0).all(axis=1)))
# Small momentum dispersion in the coherent walk
I=np.eye(6)
P=np.ones((6,6))/6
R=np.roll(I,3,axis=0)
B=(I-R)/2
A=(I+R)/2-P
def U(k,t):
    C=np.exp(-1j*t)*P+np.exp(1j*t)*B-A
    u=np.exp(-1j*dirs@k)[:,None]*C
    assert np.max(abs(u.conj().T@u-I))<1e-13
    return u
def energy(k,t):
    z=-np.angle(eigvals(U(k,t)))
    return z[np.argmin(abs(z-t))] if t else z[(z>1.e-7)&(z<1.)].max()
for v in [[1,0,0],[1,1,1]]:
    v=v/np.linalg.norm(v)
    for t in [0.,.05,.2,.5]:
        y=[]
        for p0 in [.002,.001,.0005]:
            e=energy(p0*v,t)
            y.append(2*(e-t)/p0**2 if t else e/p0)
        th=1/(3*tan(t)) if t else 1/sqrt(3)
        assert abs(y[-1]/th-1)<1e-5
        print('axis' if v[1]==0 else 'diagonal','theta',t,'estimates',*('%.7f'%x for x in y),
              'limit %.7f rest-to-inertial %.7f'%(th,t/tan(t) if t else 1.))
# Clock and phase can be changed without changing count topology.
# Directed unit translations, one closed diamond. No absolute count scale.
for r in [1,2,3,6]:
    l,j=6*r,6//r
    assert (l+j)**2-(l-j)**2==144
    print('rescaling',r,'T X proper',l+j,l-j,12)
