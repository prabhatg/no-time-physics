"""Spacelike BD4 response by interval-enclosed Mellin moments."""
from flint import arb as r, ctx
from math import factorial
ctx.prec=320
C=r.pi()/24
scale=r(4)/r(6).sqrt()
N=160
def moment(j):
 a=r(j+2)/2
 w=a.gamma()/C**a/factorial(j)/factorial(j+1)
 if j>=N:
  return 100*a**4*w*(r(65)/4)**j
 p=-(a-1)*(2*a-3)*(2*a-1)/3
 d=(-12*a*a+24*a-11)/3
 h=(a.digamma()-C.log())/4-(r(j+1).digamma()+r(j+2).digamma())/2
 return w*p,w*(d/4+p*h)
coeff=[moment(j) for j in range(2,N)]
tail=2*(moment(N)+moment(N+1))
assert tail<r('1e-110')
def wave(Z):
 assert Z>r(1)/256 and Z<65
 L=(Z/4).log()/2
 w=Z/4
 u=r(0)
 for x,y in reversed(coeff):
  u=w*u+x*L+y
 return -Z+scale*r.pi()/2*(w*w*u+r(0,tail))
def F(Q):
 return Q/-wave(Q)
def factor(length,Q):
 if not length:return r(1)
 return F(length*length*Q)
if __name__=='__main__':
 import numpy as np
 from scipy.integrate import quad
 from scipy.special import k1
 print('Z,F (lower 10^-15 tick),numerical integral agrees within 2e-10')
 for z in (.25,1,4,16,64):
  f=F(r(z))
  def kernel(s):
   t=np.pi*s**4/24
   return s*s*k1(s*np.sqrt(z))*np.exp(-t)*(1-9*t+8*t*t-4*t**3/3)
  q=quad(kernel,0,8,epsabs=2e-13,epsrel=2e-13)[0]
  g=4/np.sqrt(6)*(-1+4*np.pi*q/np.sqrt(z))
  assert abs(float(f)+z/g)<2e-10
  print(z,int((f*10**15).floor().unique_fmpz()))
