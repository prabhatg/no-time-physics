"""Signed spectral weight and work against a divergence-free test."""
from kernel import ft
import numpy as np
from scipy.special import j1,erfcx
from scipy.integrate import quad
pi=np.pi
def integral(f,a,b):return quad(f,a,b,epsabs=1e-13,epsrel=1e-12,limit=300)[0]
def continuum(v):
    if v==0:return -1/(4*np.sqrt(pi))
    return -2/(np.sqrt(pi)*v)*integral(lambda r:r**2*np.exp(-r**4)*j1(v*r),0,4)
print('v, scaled continuum density, elementary upper bound')
for v in (0,.5,1,2,4,6,8,10):
    print(v,'%.10g %.10g'%(continuum(v),-1/(4*np.sqrt(pi))+v*v/64))
print('continuous mass through v=24', '%.10g'%integral(lambda v:2*v*continuum(v),0,24))
J=integral(lambda k:k**4*ft(k)**2*np.exp(-k*k),0,14)/(3*pi)
print('spatial work prefactor %.10g'%J)
print('N lambda direct integral at .5, fraction of continuum, L2 analytic, L2 spectral quadrature, work')
for N in (128,512,2048):
    lam=N/16
    a=np.sqrt(lam)/pi**1.5
    impulse=4*pi*a*integral(lambda t:integral(lambda r:r*r*np.exp(-lam*(t*t-r*r)**2),0,t),0,.5)
    z=1/(8*np.sqrt(lam))
    D=(6*z*z+4*z**4)*erfcx(z)-(4*z+4*z**3)/np.sqrt(pi)
    Q=integral(lambda s:continuum(np.sqrt(s)/lam**.25)/np.sqrt(lam)*s*s*np.exp(-s),0,72)
    assert abs(D-Q)<1e-11 and D<0
    print(N,'%g %.10g %.10g %.10g %.10g %.10g'%(lam,impulse,8*impulse,D,Q,J*D))
