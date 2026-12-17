"""Conditional independent fit. Lee thesis, Tables 4.3, 11.3, 11.4 and A.1."""
import numpy as np
from scipy.special import j0, j1, jv
from scipy.integrate import quad
from functools import lru_cache
data=np.loadtxt("runs.csv",delimiter=',',skiprows=1,usecols=range(1,9))
assert data.shape==(95,8) and np.isfinite(data).all()
gap,gs=data.T[:2]
d,s=data[:,2::2].T,data[:,3::2].T
assert min(gap)>0 and s.min()>0
p=.0086543123993
r=1-2*p
a=2*np.array([1,r])/(3*p)
hc=197.3269804593025
print('runs',len(gap),'gap',gap.min(),gap.max(),'gap sigma',gs.min(),gs.max())
def radial(n,x):
    # integral of y J_n(y) dy from 0 to x for even n
    high=x>=n
    y=np.maximum(x,n)
    j,k=j0(y),j1(y)
    z=1-j
    for l in range(1,n+1):
        j,k=k,2*l/y*k-j
        if l%2:z-=2*k
    out=y*k+n*z
    b=x[~high]
    out[~high]=b*jv(n+1,b)+n*(1-j0(b)-2*sum(jv(l,b) for l in range(2,n+1,2)))
    return out
for n in (120,18,54):
    for x in [n*.9,n*1.2,200.]:
        q=quad(lambda t:t*jv(n,t),0,x,epsabs=1e-10,epsrel=1e-12,limit=200)[0]
        assert abs(radial(n,np.array([x]))[0]-q)<1e-9
print('radial recurrence vs quadrature ok')
def model(dk,kmax):
    k=np.arange(dk/2,kmax,dk)
    kernels=[]
    for n in (120,18,54):
        ri,ro,ta,tp=(13004,22998,98.58,54.33) if n==120 else (23505,25999,98.62,54.13)
        I=(radial(n,ro*k)-radial(n,ri*k))/k**2
        # reference density contrast 20 g/cc, fitted by one independent gain per harmonic
        K=8*n*6.67430e-11*(2e4)**2*1e-15*I**2*k*dk/(9 if n==54 else 1)
        kernels.append([K,ta,tp])
    # round duplicate gaps before matrix exponentiation
    dg,index=np.unique(gap,return_inverse=True)
    @lru_cache(maxsize=8)
    def Q(mu):
        z=np.sqrt(k*k+mu*mu)
        mat=np.exp(-dg[:,None]*z)
        W=np.array([K*(-np.expm1(-ta*z))*(-np.expm1(-tp*z))/z**3 for K,ta,tp in kernels])
        return z,mat,W
    def torque(mu,delta=0):
        z,mat,W=Q(mu)
        return ((W*np.exp(-z*delta))@mat.T)[:,index]
    return torque
def fit(F):
    f=F/s
    g=np.sum(f*d/s,axis=1)/np.sum(f*f,axis=1)
    res=d/s-g[:,None]*f
    return g,np.sum(res**2,axis=1),res
def proj(F,X):
    f=F/s
    return ((X/s)-f*(np.sum(f*X/s,axis=1)/np.sum(f*f,axis=1))[:,None]).ravel()
def info(F,derivs):
    gains=fit(F)[0]
    return np.array([proj(F,gains[:,None]*X) for X in derivs]).T
def fmt(x):return ' '.join('%.8g'%v for v in np.ravel(x))
