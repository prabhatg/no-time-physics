"""One-lag energy, local causal rival, blinded-injection design. No measured relay."""
from math import pi,log,cos,sin,sqrt,atan2,exp
import numpy as np
from scipy.integrate import quad
from scipy.special import sici,ndtri,ndtr
from scipy.stats import binom
def fmt(*xs):return ' '.join('%.10g'%x for x in xs)
def window(x,split):
 def F(t):
  si,ci=sici(t)
  return (si-1j*(np.euler_gamma+log(t)-ci))/t
 z=F(x)
 return z-(1+np.exp(-.5j*x))*F(.5*x)/2 if split else z

# Equal-window smearing. Direct sine integral at two delayed probes.
def measure(split):
 def spectrum(x):
  return abs(window(x,split)*np.sinc(.025*x/pi))**2/pi if x>1e-7 else float(not split)/pi
 def integrate(fun):
  return sum(quad(lambda x:spectrum(x)*fun(x),i,i+10,epsabs=1e-13,epsrel=1.e-10,limit=100)[0] for i in range(0,5000,10))
 v=integrate(lambda x:1)
 u=integrate(lambda x:cos(2*x))
 response=2*integrate(lambda x:sin(2*x))
 # independent coarse bound for omitted smoothed variance, |B| <= (log x+4)/x
 tail=4/(.05**2*pi*5000**3)*((log(5000)+4)**2/3+2*(log(5000)+4)/9+2/27)
 assert abs(u)<tail+1e-10
 assert abs(response-(-.002719594811 if split else .3267371257))<2*tail
 return v,response,tail
def tangent(C,S):
 phi=2*atan2(1-C,S)
 p=((1-C)**2+S*S)/(2*(1-C))
 a=(sin(phi)-phi*cos(phi))/(1-cos(phi))
 b=phi*sin(phi)/(1-cos(phi))-1
 assert abs(1-p+p*cos(phi)-C)<1e-11 and abs(p*sin(phi)-S)<1e-11
 assert abs(a*(1-C)+b*S-p*phi)<1e-10 and p<=1+1e-10
 return phi,p,a,b
A=2.31760123e-7
c=299792458.;h=6.62607015e-34;hbar=h/(2*pi);tp=5.391247e-44
T=1000/c; o=2*pi*c/1.064e-6; a=2*pi*429e12
K=A*tp*T*o**2/5; Kab=A*tp*T*o*a/9
N=10*T/(h*o/(2*pi))
z=ndtri(.95)+ndtri(.9)
print('T, temperature for theta=1, photons, power in .05T, optical K, mixed K',fmt(T,hbar/T/1.380649e-23,N,10/.05,K,Kab))
for split in [False,True]:
 v,b,tail=measure(split)
 print('split, V, R/K, abs tail on V',split,fmt(v,b,tail))
 phase=Kab*b
 C=0; S=b/(2*v)
 phi,p,alpha,beta=tangent(C,S)
 print('normalized sine, phi, p, floor WL/hbarVariance, coefficients',fmt(S,phi,p,phi*p,alpha,beta))
 W=K*hbar/T*(8.7825124 if split else 13.2571416)
 print('one-photon-equivalent mode work J, lower bound J, phase per photon, mean',fmt(W,phi*p*hbar*K*v/(2*T),phase,N*phase))
 for sensor,delta,noise in [('clock',N*phase,3/1e5),('light',N*K*b,1/N)]:
  pairs=2*noise*z*z/delta**2
  print(sensor,'rad, pairs, yr at 8T per pair',fmt(delta,pairs,pairs*8*T/31557600))
# 2-site, white autos, sine cross spectrum in vacuum. Exact moment expansion.
# B -> inverse PSD integral using (r^2-delta^2)^-1; no temporal overlap for r>1.
from math import comb
from fractions import Fraction as F
m=[F(1,(k+1)**2) for k in range(49)]
d=[q-(q+sum(comb(k,i)*m[i] for i in range(k+1)))/2**(k+1) for k,q in enumerate(m)]
even=[sum((-1)**i*comb(k,i)*d[i]*d[k-i] for i in range(k+1)) for k in range(0,49,2)]
assert even[0]==0 and even[1]==-F(1,32)
v=pi*pi/12
def ceiling(r,l=.85):
 u=l*(r-1)
 x=sqrt(2/5)/(6*pi*u**2.5)
 y=x/(r-1-u)+sqrt(2/7)/(2*pi*u**3.5)
 return min(1,sqrt(x*y))
for r in [2,4,8,16,128]:
 rho=sum(float(q)/r**(2*i+1) for i,q in enumerate(even))/(pi*v)
 tail=1/(pi*v*r**51*(1-r**-2))
 assert abs(rho)+tail<ceiling(r)
 print('R/cT, vacuum ceiling, causal example, example*r^3, truncation',fmt(r,ceiling(r),rho,rho*r**3,tail))
# A triangular delay average with half-width D, x = omega*D. In [2,4],
# (x-sin x)/x^2 >= (x-1)/x^2 >= 3/16. Outside, <=1/2 from integral.
print('outside auto-mass required per unit in-band at rho=.9 x in [2,4] cold limit',fmt(2*.9*3/16))
# Single-mode *analog* test. Set alpha=beta=.5, delays in quadratures,
# matched base variance .25. Thermal occupation .1, contrast .9.
vis=.9*exp(-.5*.25*1.2)
q=.5*(1+vis*sin(.5))
# Randomize sign (delay pi/2 vs 3pi/2), flip second result, condition on acceptance.
for n in range(1,1001):
 k=int(binom.ppf(.95,n,.5))
 power=binom.sf(k,n,q)
 if power>=.90:break
print('analog q, accepted, threshold, size, power, expected issued at 80%',fmt(q,n,k,binom.sf(k,n,.5),power,n/.8))
# Marginal vs a symmetric uniform probability comparator for an illustrative count only.
j=round(n*q)
print('design count illustrative, fixed/null BF, fixed/uniform BF',fmt(j,binom.pmf(j,n,q)/binom.pmf(j,n,.5),(n+1)*binom.pmf(j,n,q)))
