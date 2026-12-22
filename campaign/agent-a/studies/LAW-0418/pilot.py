"""Design calculations only, SI. Distinguish simultaneous matter, optical and mixed precision."""
from c418 import variance,split,weight
from phys418 import broad,duration
from score import fmt,c,tp
from math import pi,log,sqrt,exp,ceil
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtri,ndtr
from scipy.stats import chi2
h=6.62607015e-34
opt=c/1.064e-6
atom=4.29e14
limit=2.31760123e-7
p=.5
e=.05
J=variance(p)
W=broad(p,e)
def P(x):
 if x<=0 or x>=1:return 0.
 if x<=p:return -x*log(p)
 return (x-p)*log((x-p)/(1-p))-x*log(x)
cross=quad(lambda x:weight(p,x)*(P(x)-P(x-e))/e,0,1,points=[p,e,p+e],epsabs=1e-11)[0]
print('V .25 .5 .75 and uniform mean',fmt(*(variance(k) for k in [.25,.5,.75]),pi*pi/6-1))
print('window, covariance kernel, observed intrinsic correlation',fmt(W,cross,sqrt(5)/3*cross/sqrt(J*W)))
for a,b in [(0,.5),(.05,2),(.1,10)]:
 print('passband fT, variance fraction',fmt(a,b,2*quad(lambda u:abs(split(2*pi*u,p))**2,a,b)[0]/J))
for m in [8,32,128]:
 print('grid mean',m,fmt(np.mean([variance((i+.5)/m) for i in range(m)])))
def K(x,y,s,t,r):
 # x,y independent readout variances; s,t are signals; r their cross.
 return ((ndtri(.95)*sqrt(x*y)+ndtri(.90)*sqrt((x+s)*(y+t)+r*r))/r)**2
year=365.25*86400
for A in [1,limit]:
 for length in ([1e3] if A==1 else [1e3,1e5,2.2e6,1e7]):
  T=length/c
  s=A*tp*T*W/5*(2*pi*opt)**2
  t=A*tp*T*J/9*(2*pi*atom)**2
  r=A*tp*T*cross/9*(2*pi)**2*opt*atom
  x=h*opt/(10*T); y=3/1e5
  # 4 phase samples of variance 1/(4N). Each Ramsey ensemble has 10^5 atoms.
  years=K(x,x,s,s,s)*T*(1+e)/year
  active=K(x,y,s,t,r)
  print('A length optical-RMS-rad clock-RMS-rad path-m tolerance-vs-shot optical-yr mixed-shots mixed-yr at 1Hz',fmt(A,length,sqrt(s),sqrt(t),c*sqrt(s)/(2*pi*opt),.1*s/x,years,active,active/year))
  if length==1e3 and A==1:
   for rate in [1,.9,.5]:
    n=K(x,x,s,s,s)/rate**2
    print('paired validity, ideal seconds',fmt(rate**2,n*T*(1+e)))
 T=1
 print('clock 1s two triplet shots, unit contrast exponent',fmt(K(y,y,A*tp*T*J/9*(2*pi*atom)**2,A*tp*T*J/9*(2*pi*atom)**2,A*tp*T*J/9*(2*pi*atom)**2),(2*pi*atom)**2*A*tp*T/9))
# 1-s benchmark stability and .6 s Ramsey gate, cavity roundtrip short.
N=10000
for T in [.6,1]:
 var=tp/T*(1/5+2/9+2/9)
 sig=1e-16
 ratio=var/sig**2
 cutoff=chi2.ppf(.95,N)
 # Normalized log LR with known variance and nominal squared residual mean sig^2.
 def loglr(a):
  z=a*ratio
  return .5*N*(z/(1+z)-np.log1p(z))
 print('cavity T event RMS relative variance power LR1 BF at nominal residual',fmt(T,sqrt(var),ratio,chi2.sf(cutoff/(1+ratio),N),exp(loglr(1)),quad(lambda a:exp(loglr(a)),0,1)[0]))
# Joint cross-product stress simulation on 4096 independent trials per experiment.
# Exact sufficient draws for Gaussian products via Bartlett factorization.
rng=np.random.default_rng(418)
n=4096
z=ndtri(.95)
R=200000
amp=(z+ndtri(.90))/sqrt(n)
for name,a in [('zero',0),('positive',amp),('common nuisance',amp)]:
 v=1+a
 U=rng.chisquare(n,R)
 Z=rng.standard_normal(R)
 val=(a*U+np.sqrt(v*v-a*a)*np.sqrt(U)*Z)/n
 print(name,'true, average, rejection',fmt(a,val.mean(),np.mean(val>z/sqrt(n))))
 if a:assert abs(np.mean(val>z/sqrt(n))-ndtr((a*sqrt(n)-z)/sqrt(v**2+a**2)))<.005
 else:assert abs(np.mean(val>z/sqrt(n))-.05)<.003
