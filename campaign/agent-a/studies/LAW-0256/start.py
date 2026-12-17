from scipy.integrate import DOP853,quad
from scipy.optimize import brentq
import numpy as np,ctypes as ct,sys
from math import pi,sqrt
from concurrent.futures import ThreadPoolExecutor
P=np.ctypeslib.ndpointer(float,flags="C_CONTIGUOUS")
march=ct.CDLL('./first.so').march
march.argtypes=[ct.c_int,ct.c_double,ct.c_int]+[ct.c_double]*4+[P]*5
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
gamma=mi**2/(64*pi*v0**2)
def p(y):return y*y*sqrt(2-y**4)/4
top=2**.25
I=2*quad(p,0,top,epsabs=1e-14,epsrel=1e-13)[0]
J=2*quad(lambda y:y**6*p(y),0,top,epsabs=1e-14,epsrel=1e-13)[0]
def seeds(n,k0,kmax,seed,amp,order,Y):
 r=np.random.default_rng(seed)
 modes=np.fft.fftfreq(n)*n
 wave=np.meshgrid(modes,modes,modes,indexing='ij')
 radius=np.sqrt(sum(t*t for t in wave))*k0
 k2=sum((n*k0/pi*np.sin(pi*t/n))**2*(1+int(order==4)*np.sin(pi*t/n)**2/3) for t in wave)
 t=-sqrt(8)/Y
 # Wigner covariance at a common time. Independent Hermitian Gaussian coordinates.
 def noise():
  z=np.zeros(radius.shape,complex)
  a=sorted(tuple(int(round(t[i])) for t in wave) for i in zip(*np.where((radius>0)&(radius<=kmax*1.00001))))
  for x in a:
   if x>tuple(-u for u in x):
    z[x]=complex(*r.standard_normal(2))/sqrt(2)
    z[tuple(-u for u in x)]=z[x].conjugate()
  return z
 k=np.sqrt(k2);k[0,0,0]=1
 norm=amp*mi/v0/np.sqrt(2*k*(2*pi/k0)**3)
 u=k*t
 F=(1-3j/u-3/u**2)*np.exp(-1j*u)
 dF=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*F)
 a,b=noise(),noise()
 def real(x):return np.fft.ifftn(x).real.flatten()*n**3
 delay=norm*(-3/(k**2*sqrt(8)))*a
 return real(norm*(F.real*a+F.imag*b)),real(norm*(dF.real*a+dF.imag*b)),real(-k2*delay)*32*I,real(delay)
