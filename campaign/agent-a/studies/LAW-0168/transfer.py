"""Finite-band induced ISW. Independent of DESI. Hubble length=1."""
import numpy as np
from scipy.special import spherical_jn
from scipy.integrate import solve_ivp, cumulative_trapezoid
from math import pi
ai=1/1100
def solve(n,nk,K,eds=False):
 def bg(t,y):
  a,m0,m1,m2,x=y
  speed=np.sqrt(a if eds else .00009+.3*a+.69991*a**4)
  return speed,a**4,m0,2*m1,4*pi*m2
 def done(t,y):return y[0]-1
 done.terminal=True
 sol=solve_ivp(bg,(0,5),[ai,0,0,0,0],events=done,rtol=2e-12,atol=1e-16,dense_output=True)
 L=sol.t[-1];h=L/n
 r=np.linspace(0,L,2*n+1)
 a,_,_,_,x=sol.sol(L-r)
 H=1/np.sqrt(a) if eds else np.sqrt(.00009+.3*a+.69991*a**4)/a
 B=np.zeros_like(a) if eds else 3*.69991*a**2-.00009/a**2
 k=(np.arange(nk)+.5)*K/nk
 g=2*spherical_jn(2,np.outer(r,k))
 def rhs(y,i):
  P,S,C,V=y
  return np.array([-B[i]*S,P-3*H[i]*S+g[i],.5/a[i]**2*S+k*k*V/3,-C])
 y=np.zeros((4,nk))
 R=np.zeros((n+1,nk))
 for i in range(0,2*n,2):
  p=rhs(y,i)
  q=rhs(y+h*p/2,i+1)
  u=rhs(y+h*q/2,i+1)
  y+=h/6*(p+2*q+2*u+rhs(y+h*u,i+2))
  _,S,C,V=y
  j=i+2
  R[j//2]=-2*a[j]**2*S+4*a[j]**4*(C*H[j]-V*k*k/3)
 a=a[::2];x=x[::2];r=r[::2]
 # Poisson term, convolution with past ball, causal in observer lookback r.
 from scipy.signal import fftconvolve
 ball=4*pi*(r[:,None]**2/k)*spherical_jn(1,np.outer(r,k))
 Z=h*fftconvolve(R*np.exp(-x[:,None]),ball,axes=0)[:n+1]
 def rms(y):
  return np.sqrt(5/(2*pi**2)*K/nk*np.trapezoid((y*y)@(k*k),dx=h))
 M=rms(Z*a[:,None]**2)
 J=rms(cumulative_trapezoid(R,dx=h,axis=0,initial=0)*a[:,None]**(-2.5))
 hbar=6.582119569e-16
 rho=3*(2.435e27*2.2e-18*hbar)**2
 eps=3*(1.973269804e-7/1e-7)**2/(4*9.314941e8)
 beta=(5/3)*eps*(2.2e-18*hbar)**3/rho*.05*4.3e-31/2.2e-18
 print('EdS' if eds else 'reference',n,nk,K,'x %.9g membrane %.8g packet %.8g hist_rms %.8g'%(x[0],M,J,J*np.sqrt(beta)),flush=True)
 return M
if __name__=='__main__':
 for eds in (True,False):
  for n,nk,K in [(512,160,20),(1024,320,20),(2048,640,40)]:
   m=solve(n,nk,K,eds)
  for b in (.69991,.0069991,.0000069991):
   print('b, one and 4096 sector first-term rms %.8g %.8g %.8g'%(b,m*b,m*b/64))
