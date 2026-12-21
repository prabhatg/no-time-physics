"""Numerical mean inverse test. Dimensionless spatial Fourier modes, source at 1/3."""
import numpy as np
from math import comb,pi,sqrt,factorial
from scipy.integrate import solve_ivp
from functools import lru_cache
from numpy.polynomial.legendre import leggauss
v=np.array([1,-9,16,-8,0,0])
def dil(w):return 2*np.arange(6)*np.roll(w,1)-2*np.arange(1,7)*w
w=v+.02*dil(v)+.03*dil(dil(v))
slope=sqrt(6)/4*1.05
@lru_cache(None)
def coeff(p):
 u,g=leggauss(12);u=(u+1)/4;g=g/4
 return [(j,96*comb(4*p,j)/((j+1)*(j+3))) for j in range(0,4*p+1,2)]
def inverse(p,s,n,ng,ks):
 # Kernel row from every earlier t to current t. Iterate off-contact resolvent.
 u,g=leggauss(ng);u=(u+1)/2;g=g/2
 dt=1/(3*n)
 t=1/3+np.arange(n+1)*dt
 y=np.zeros((n+1,len(ks)))
 cf=w/np.array([factorial(j) for j in range(6)])
 for i in range(1,n+1):
  T=(t[i]-t[:i])[:,None]
  l=np.sqrt(pi*s/24)*T**2
  M=0
  # integrate (3*t_src+3*T*(u+beta*y))^(4p) on the boosted diamond
  for j,c in coeff(p):
   power=4*p-j
   a=(3*t[:i])[:,None]
   # Sum the binomial coefficients using the moment helper below
   m=sum(comb(power,k)*a**(power-k)*(3*T)**k*mom(j,k) for k in range(power+1))
   if j==0:
    low=np.sqrt(np.maximum(0,1-10/(l*np.sqrt(c*m))))
    b=low+u*(1-low)
   M+=c*m*(3*T*b)**j
  X=(l*(1-b*b))**2*M
  V=g*b*b*np.exp(-X)*np.polynomial.polynomial.polyval(X,cf)*(1-low)
  left=4*pi*s*T[:,0]**3*(3*t[:i])**(4*p)
  for h,k in enumerate(ks):
   K=left*(V if k==0 else V*np.sinc(b*T*k/pi)).sum(axis=1)
   correction=dt**4*8*pi*s*w[0]/720
   y[i,h]=(K[0]*(1-correction)+dt*(K@y[:i,h]))/(1+correction*(3*t[i])**(4*p))
 return slope*y[-1]/sqrt(s)
@lru_cache(None)
def mom(j,k):
 u,g=leggauss(12);u=(u+1)/4;g=g/4
 def z(l):return sum(g*u**(j+3)*(u**l+(1-u)**l))
 return z(k)
if __name__=='__main__':
 ks=[0,6]
 print('weights',*['%.3f'%x for x in w])
 for p in [1,2]:

  def ode(k,curv):
   return solve_ivp(lambda t,z:[z[1],-(k*k+curv*2*p*(p-1)/t**2)*z[0]],(1/3,2/3),[0.,1.],rtol=1e-12,atol=1e-14).y[0,-1]/2**p
  ref=np.array([ode(k,1) for k in ks])
  print('p',p,'local, conformal',*['%.8g'%x for x in [*ref,*[ode(k,0) for k in ks]]])
  for s in [32000,2**20,2**24,2**28]:
   for n,ng in [(192,48),(384,64),(768,80)]+([(1536,88)] if s==2**28 else []):
    val=inverse(p,s,n,ng,ks)
    print(p,s,n,ng,*['%.6g'%x for x in val/ref],flush=True)
