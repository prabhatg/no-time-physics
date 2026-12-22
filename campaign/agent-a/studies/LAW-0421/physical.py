"""Independent idealized light-link audit. No observed data or fit."""
from math import pi, sin, cos, sqrt
from scipy.integrate import quad
from scipy.special import k0
import numpy as np
from numpy.polynomial.legendre import leggauss

def integral(f, lo, hi):
    return quad(f,lo,hi,epsabs=1e-11,epsrel=1e-11,limit=300)[0]

# Isotropic massless pole. s/r=1. Equal-time, coordinate-held and free.
mu,w=leggauss(128)
w=w/2
for i,name in enumerate(('ideal','held','free')):
    a=mu if i==0 else 1-mu
    amp=1+mu if i==2 else np.ones_like(mu)
    power=lambda x: w @ (2*(amp*np.sin(a*x/2))**2)
    ratio=6*power(1e-5)/1e-10
    assert abs(ratio-[1,4,1.6][i])<1e-9
    numeric=(2/pi)*integral(lambda x:x*x*k0(x)*power(x),0,80)
    exact=w @ (amp**2*(1-(1-2*a*a)/(1+a*a)**2.5))
    assert abs(numeric-exact)<1e-10
    if not i: assert abs(exact-1+2**(-1.5))<1e-10
    print(name,'low_power_ratio %.10f integrated %.10f analytic %.10f'%(ratio,numeric,exact))

# Free light link, single Fourier frequency. Each pair lists (kc/omega, omega*d_rho).
modes=[(1.,.3),(.61,.5),(.07,.2)]
t=np.concatenate([mu*v for v,p in modes])
b=np.concatenate([w*v*p for v,p in modes])
W=sum(p for v,p in modes)
N=sum(v*p for v,p in modes)
B=sum(v*p*(1-v**2/3) for v,p in modes)

def cross(x):
    D=np.exp(1j*x)
    F=np.exp(1j*x*t)
    ab=(1+t)*(D-F)
    ba=(1-t)*(D*F-1)
    return (b @ (ab*ba.conj())).real/2
def J(x):
    return integral(lambda y:sin(x-y)*cross(y),0,x)
def target(x):
    return sum(p*(v-sin(v*x)/x) for v,p in modes)

for n in [1,4,10]:
    L=2*pi*n
    U=L+pi/2
    NL=-J(L)
    BU=-2*J(U)/U
    assert abs(NL-target(L))<1e-10
    assert abs(NL-N)<=W/L and abs(BU-B)<=2*W/U**2
    print('n',n,'node %.11f exact %.11f recovered_N %.11f recovered_B %.11f'%(NL,target(L),NL,BU))
    for x in [0.5,2.,4.75]:
        f=lambda a,d:a*(1-cos(x))-d*x*sin(x)/2-J(x)
        assert abs(f(N,B)-target(x))<1e-10
        bias=abs(f(NL,BU)-target(x))
        bound=W*((1-cos(x))/L+x*abs(sin(x))/U**2)
        assert bias<=bound
        print('x %.3f target %.11f bias %.11f bound %.11f'%(x,target(x),bias,bound))
print('N %.11f B %.11f'%(N,B))
