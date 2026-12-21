"""Independent Leo T only. python independent392.py [n(cm^-3)].
The second primitive of the line-width likelihood evaluated at the corners
of a rectangle gives its double integral. Integrate in y=(T/6000)^.6.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad_vec
from functools import lru_cache
import sys
x=7.1
err=.4
hbar=6.582119569e-25
m=.938272
T0=6000.
T1=7552.
C0=7e-30
C1=1.46e-29
Tstar=118348.
def y(T): return (T/T0)**.6
def T(y): return T0*y**(5/3)
def exp(T): return np.exp(Tstar*(1/T1-1/T))
a,b=np.linalg.solve([[1.,exp(T0)],[y(T1),1.]],[1.,C1/C0])
def cooling(Y,metal=False):
    if metal: return Y
    return a*Y+b*exp(T(Y)) if Y>0 else 0.
def derivative(Y,metal=False):
    if metal: return 1.
    return a+b*exp(T(Y))*Tstar/T(Y)*(5/3)/Y if Y>0 else a
def width(Y,vs):
    return np.sqrt(x*x*T(Y)/6100+np.asarray(vs)**2)
def likelihood(Y,vs):
    return np.exp(-.5*((width(Y,vs)-x)/err)**2)
@lru_cache(None)
def prim(H,metal,vs):
    def integrand(Y):
        return derivative(Y,metal)*likelihood(Y,vs)*np.array([[1.],[H-cooling(Y,metal)]])
    top=brentq(lambda Y:cooling(Y,metal)-H,0,max(3,H+1),xtol=1.e-14)
    return quad_vec(integrand,0,top,epsabs=1.e-13,epsrel=2.e-13)[0]
def results(n,kmax=1.e-51,f=1.,metal=False,vs=(0,2,4),Hmax=2.):
    k0=m*hbar*C0/(3*n)
    Tmax=6100*((x+1.644854*err)**2-np.asarray(vs)**2)/(x*x)
    endpoints=k0*np.array([cooling(y(t),metal) for t in Tmax])/f if f else np.full_like(Tmax,np.inf)
    z0,p0=prim(Hmax,metal,vs)
    z0=z0/Hmax
    c=f*kmax/k0
    def integral(r):
        if c==0.:return z0*r
        return (prim(Hmax+c*r,metal,vs)[1]-prim(c*r,metal,vs)[1]-p0)/(c*Hmax)
    z=integral(1.)
    ratio=z0.mean()/z.mean()
    q=brentq(lambda r:integral(r).mean()/z.mean()-.95,0,1)
    print('n=%.10g f=%.10g prior=%.6g v=%s metal=%s hmax=%g k0=%.9g'%(n,f,kmax,vs,metal,Hmax,k0))
    print('Z0=%.9g Z1=%.9g BF01=%.9g q95=%.9g caps='% (z0.mean(),z.mean(),ratio,kmax*q),endpoints)
def extrapolation(n):
    K=1.e-51*3*n/(m*hbar*C0)
    def weight(t):
        H=cooling(y(t))
        def positive(x):
            if x<=0:return 0
            q,l=prim(H,False,(0,2,4))
            q0,l0=prim(H-x,False,(0,2,4))
            return np.mean(x*q-l+l0)
        return (positive(H)-positive(H-2)-positive(H-K)+positive(H-2-K))/(2*K)
    z=weight(15000)
    print("fractions below 6000, above 7552, above 8000 %.9g %.9g %.9g"%(weight(6000)/z,1-weight(7552)/z,1-weight(8000)/z))
if __name__=='__main__':
    np.set_printoptions(precision=9)
    print('a,b= %.9g %.9g'%(a,b))
    n=float(sys.argv[1]) if len(sys.argv)>1 else .07
    extrapolation(n)
    results(n)
    for v in [0,2,4]:results(n,vs=(v,))
    for f in [.75,1.25,.5,.1,.01,0.]:results(n,f=f)
    for p in [1.e-50,1.e-52]:results(n,kmax=p)
    results(n,metal=True)
    results(n,Hmax=.5)
    print('erg-based rates')
    factor=624.150907446
    C0*=factor
    C1*=factor
    for p in (1.e-51,factor*1.e-51,1.e-48):
        results(n,kmax=p)
