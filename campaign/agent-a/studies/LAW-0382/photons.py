"""Conditional complex amplitudes and actual Bernoulli detector outcomes.
Counts independent by gate. Phases and per-gate energies externally set.
"""
import numpy as np
from math import sqrt,exp
from flint import arb as A,ctx
ctx.prec=144
p,q,r=A(2)/3,A(10)/13,A(100)/187
eta=A(1)/10
b,d=[1/(1+eta*(4+k*A(8).sqrt())) for k in (1,-1)]
assert abs(1/(p*q)-1/r-(1/b-1/d)**2/4)<A('1e-30')
g=r-p*q
# influence function of sample covariance, correlated estimates
prob=[r,p-r,q-r,1-p-q+r]
influence=[(x-p)*(y-q)-g for x,y in [(1,1),(1,0),(0,1),(0,0)]]
sd=sum(w*v*v for w,v in zip(prob,influence)).sqrt()
print('p q r excess bright dim sd',*[round(float(t),9) for t in (p,q,r,g,b,d,sd)])
for e1,e2 in [(.1,.1),(.05,.1),(.05,.05)]:
 z=(1+5*e1)*(1+3*e2)
 print('eta1 eta2 excess',e1,e2,round(1/(z-8*e1*e2)-1/z,8))
rng=np.random.default_rng(382)
N=10000
def amp(s):return (rng.standard_normal(s)+1j*rng.standard_normal(s))/sqrt(2)
def quiet(E):return rng.random(E.shape)<np.exp(-.1*abs(E)**2)
for tag in ('shared','independent','scramble'):
 vals=[]
 for j in range(50):
  shape=(20,N)
  Z=amp(shape)
  Y=amp(shape) if tag=='independent' else Z
  U=2*Z+amp(shape)
  V=sqrt(2)*Y+amp(shape)
  if tag=='scramble': V*=np.exp(2j*np.pi*rng.random(shape))
  x,y=quiet(U),quiet(V)
  t=(x*y).mean(axis=1)-x.mean(axis=1)*y.mean(axis=1)
  vals.extend(t)
 frac=np.mean(np.array(vals)>.01)
 print(tag,'mean sd >gate',round(np.mean(vals),7),round(np.std(vals,ddof=1),7),int(1000*frac))
 # Separate prepared phase settings, 100,000 gates per port
 def port(sign):
  z=amp(100000)
  a=2*z+amp(100000)
  y=amp(100000) if tag=='independent' else z
  c=sqrt(2)*y+amp(100000)
  if tag=='scramble':c*=np.exp(2j*np.pi*rng.random(100000))
  return quiet((a+sign*c)/sqrt(2)).mean()
 P,Q=port(1),port(-1)
 print(tag,'bright dim and inferred eta^2 |C|^2',P,Q,round((1/P-1/Q)**2/4,7))
# Contrast suppression with random delay phi of Gaussian width sigma
for s in [0,1,2,3]:
 print('phase rms and visibility',s,round(exp(-s*s/2)/sqrt(2),7))
# Four-detector discriminator, analytical expectation only
z=A(1)/4
h=A(3)/8+A(3)/4*(A(1)/2).log()
print('HD opposite orthogonal tetrad',*[round(float(v),9) for v in [z,h,z*z-h*h]])
assert z*z-h*h>A('.041')
# Difference of published fitted widths in 2603.01764, uncertainty with unknown covariance
print('width difference ns and marginal error range',round(172.8-149,2),2-.6,2+.6)
