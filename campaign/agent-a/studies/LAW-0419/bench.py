"""Frozen optical templates and one deliberately extreme energy-transfer test."""
from math import pi,log,sqrt,hypot,exp
from scipy.integrate import quad
from scipy.stats import chi2
from scipy.special import ndtri,ndtr
from pathlib import Path
import numpy as np
import contextlib,io
from score import holo,gw,fmt,c,tp

h=6.62607015e-34
kb=1.380649e-23
r=sqrt(4*log(3))
A=2*r/3
z=ndtri(.95)
zd=z+ndtri(.90)
print('cell ratio, area m2, time s, equivalent A',fmt(r,(r*tp*c)**2,r*tp,A))
with contextlib.redirect_stdout(io.StringIO()):
 H=holo(); G=gw()
for name,(y,sd,u),gain in [('Holometer',H,.1),('O4a_HL',G,0)]:
 def ll(a):
  e=hypot(sd,gain*a)
  return log(sd/e)+.5*((y/sd)**2-((y-a)/e)**2)
 # Integrate in SD units with a second variable for the gain prior.
 def marginal(upper,m):
  t=min((upper/sd)**(1/m),50**(1/m))
  return (sd/upper)**(1/m)*quad(lambda q:exp(ll(sd*q**m)),0,t,epsabs=1e-13)[0]
 print(name,'logLR, power, upper on g',fmt(ll(A),ndtr((A-z*sd)/hypot(sd,gain*A)),sqrt(u/A)))
 for top,m in [(r,1),(1.,1),(r,2),(A,2)]:
  b=marginal(top,m)
  print('top,m, free/null, log10 fixed/free',fmt(top,m,b,(ll(A)-log(b))/log(10)))
 assert abs(marginal(1.,1)/(.389693917 if gain else 1.74367597e-7)-1)<1e-6
for T in [.6,1.]:
 n=10000
 v=tp/T*(1/5+4/9)
 def l(a):
  d=a*v/1e-32
  return -.5*n*(np.log1p(d)-d/(1+d))
 bf=1/quad(lambda a:exp(l(a)-l(A)),0,r)[0]*r
 print('clock design T rms power fixed/free',fmt(T,sqrt(A*v),chi2.sf(chi2.ppf(.95,n)/(1+A*v/1e-32),n),bf))
print('O4a median PSD ratios model / detector',fmt(*(A/v for v in [.00365740507,.00230791783])))
P=kb*log(3)/(r*tp)
print('one trit each crossing at 1 K W, CUORE 12 mK W, allowable fraction',fmt(P,P*.012,9.5e-6/(P*.012)))
# 1911.04406 main text followed by abstract rounding. Hz after division by 2pi.
for rate,err in [(20600,2300),(21000,3000)]:
 k=h*305000*2*pi
 y,sd=k*rate,k*err
 u=y+z*sd
 print('Delić power W, SD, U95, fraction, q90 (zero-known-background)',fmt(y,sd,u,u/P,zd*sd/P))
 for width in [1.,1e-42,1e-45]:
  mu=P*width
  # Conditional stress comparison with zero additional heating sources.
  logZ=log(ndtr((mu-y)/sd)-ndtr(-y/sd))-log(mu)
  def logBF(p):return (-.5*((p-y)/sd)**2-log(sd*sqrt(2*pi))-logZ)/log(10)
  print('width, log10 BF full/free, zero/free, nominal power full',fmt(width,logBF(P),logBF(0),ndtr(P/sd-z)))
 # Example with independent conventional heating uniform in [0, 2*observed].
 # Sensitivity only. For uniform added heat 0..P, marginal proportional to
 # integral for b between 0 and 2y of Phi((y-b)/sd), exactly y up to negligible tails.
 print('free/zero for background U[0,2y], width=1',fmt(y/P/(2*ndtr(y/sd)-1)))
for key in ['h','l']:
 a,=[float(line.split()[2]) for line in Path('gw.txt').read_text().splitlines() if line.split()[0]==key and float(line.split()[1])==40.]
 # One test mass, no cancellation, one-sided white force.
 force=40*(2*pi*40)**2*4000*a
 power=force**2/(4*40)
 print('O4a',key,'strain ASD F ASD P fraction',fmt(a,force,power,power/P))
print('single contact uncompute carries trit, cost fraction free, equal model BF',1)
