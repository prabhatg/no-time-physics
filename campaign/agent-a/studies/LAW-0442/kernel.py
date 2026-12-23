"""Return spectrum via a rotated Laplace contour, plus an independent real DC integral."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad,quad_vec
from scipy.optimize import brentq
pi=np.pi
C=6**1.5/(4*pi)
def heat(t):
    # exp(-t) I0(t/3)^3, evaluated for Re(t)>0
    if abs(t)>1.e5:
        return (3/(2*pi*t))**1.5*(1+3/(8*t)+81/(128*t*t))**3
    return (ive(0,t/3)*np.exp(-1j*t.imag/3))**3
def chi(z):
    return quad(lambda u:(2*heat(u**-2-1).real/u**3)*np.exp(-z*(u**-2-1)),0,1,epsabs=1e-12,epsrel=1e-12)[0]
def delta(om,angle=pi/4):
    rot=np.exp(1j*angle)
    def integrand(x):
        t=rot*np.exp(x)
        return -np.expm1(1j*om*t)*heat(t)*t
    # Beyond t=1e5/om the dynamic part vanishes. Continue the static tail.
    L=1.e7/om
    return quad_vec(integrand,-36,np.log(L),epsabs=1e-33,epsrel=2e-10)[0]+2*(3/(2*pi))**1.5/np.sqrt(rot*L)*(1+3/(8*rot*L))
