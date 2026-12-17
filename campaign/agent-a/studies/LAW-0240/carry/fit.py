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
def logZ(X,width):
    # exact multiplicative Gaussian calibration integral, truncated to positive gain
    x=X/s
    tau=1/width**2
    a=(x*x).sum(-1)+tau
    u=((d/s*x).sum(-1)+tau)/a
    Q=((d/s-u[...,None]*x)**2).sum(-1)+tau*(u-1)**2
    return (-Q/2-.5*np.log(a/tau)+log_ndtr(u*np.sqrt(a))-log_ndtr(1/width)).sum(-1)
from scipy.special import log_ndtr, logsumexp
from numpy.polynomial.legendre import leggauss
def integrate(fn,N):
    x,w=leggauss(N)
    return logsumexp(fn((1+x)/2),b=w/2)
def compare(fn):
    a,b=[integrate(fn,n) for n in (64,128)]
    assert abs(a-b)<1e-6
    return b
sig=2.3e-5
for hub,p in [(False,.1),(True,1e-5)]:
    r=1-2*p
    a=8*p/(3*r) if hub else 2*(1+r)/(3*p)
    gamma=lambda u:(1+a/2-u)/(1+a+u)
    D=lambda u:((gamma(u)-1-2.1e-5)**2-(2.1e-5)**2)/(-2*sig**2)
    print('long limit site hub gamma Iu logBF u=0',hub,fmt([gamma(0),0 if hub else ((2+1.5*a)/(1+a)**2/sig)**2,D(0)]))
f=model(2e-5,.5)
def analyze(delta):
    F=f(0,delta)
    T=lambda m:f(m/hc,delta)
    chi=lambda X:fit(X)[1].sum()
    print('gap shift Newton chi2',delta,fmt(chi(F)))
    for name,p in [('repair',0),('leaf',.1),('hub',1e-5)]:
        r=1-2*p
        X=F.copy()
        if name=='leaf':X+=2/(3*p)*(T(20)+r*T(20/np.sqrt(r)))
        if name=='hub':X+=8*p/(3*r)*T(20/np.sqrt(r))
        for m in [6.3,13.4,20.]:
            Y=T(m) if name!='hub' else np.zeros_like(X)
            if name=='hub' and m!=20:continue
            A=X+Y/3
            I=np.linalg.norm(info(X,[Y]))**2
            print(name,'ms dchi0 dchi1/3 Iu0',fmt([m,chi(X)-chi(F),chi(A)-chi(F),I]))
            if not delta:
                for w in [.1,1.]:
                    base=logZ(F,w)
                    ll=lambda u:logZ(X+u[:,None,None]*Y,w)-base
                    print('width logBF point1/3 flat',fmt([w,logZ(A,w)-base,compare(ll)]))
for shift in [0,-1,1]:analyze(shift)
