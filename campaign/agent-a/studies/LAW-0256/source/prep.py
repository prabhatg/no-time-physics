import numpy as np
from math import pi,sqrt
from scipy.integrate import quad
G=1500.;mi=10.7819495619;v0=1180484.28888;H=G**2/(sqrt(3)*2.435e18*mi)
y0=.1
def p(y):return y*y*sqrt(2-y**4)/4
start=-quad(lambda y:1/p(y),y0,2**.25,epsabs=1.e-10)[0]
p0=sqrt(p(y0)**2-6*H*quad(p,0,y0)[0])
def init(n,k0,m,seed,c):
 r=np.random.default_rng(seed)
 k=k0*np.arange(1,m+1)
 assert 2*m<n
 def noise():
  return r.standard_normal((nbase,2))[:m]@np.array([1,1j])/sqrt(2)
 def wave(a):return np.fft.irfft(np.r_[0j,a/sqrt(2)],n=n,norm='forward')
 nbase=512
 t=-sqrt(8)/y0
 u=k*t
 F=(1-3j/u-3/u**2)*np.exp(-1j*u)
 dF=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*F)
 a,b=noise(),noise()
 norm=mi/(2*pi*v0)*np.sqrt((k**2-(k-k0)**2)/2)
 y=y0+wave(norm*(F.real*a+F.imag*b))
 v=p0+wave(norm*(dF.real*a+dF.imag*b))
 return y,v
