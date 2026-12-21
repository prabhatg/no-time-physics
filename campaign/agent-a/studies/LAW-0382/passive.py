"""Physical covariance model on independent bosonic cut modes."""
import numpy as np
from numpy.linalg import norm,eigvalsh,svd
from math import sqrt
def adj(x):return x.conj().T
def grams(x):return x@adj(x)
def noise(x,v=.75):return v*(np.eye(len(x))-grams(x))
def step(C,x,v=.75):return x@C@adj(x)+noise(x,v)
def same(A,B):assert norm(A-B)<1.e-9
I=np.eye(2)
v=.75
for name,w in [('0',1),('pi/2',1j),('pi',-1)]:
 x=np.array([[1,1],[1,w]],complex)/2
 C=step(1.75*I,x)
 same(C, v*I+grams(x))
 same(step(v*I,x),v*I)
 assert min(eigvalsh(noise(x)))>-1e-12
 # Factor contraction into 4 stages U D^(1/4), D^(1/4), D^(1/4), D^(1/4) V†
 u,s,h=svd(x)
 d=np.diag(s**.25)
 A=1.75*I
 for a in [d@h,d,d,u@d]:A=step(A,a)
 same(A,C)
 # Strip cross terms at the last noise addition. Check quantum feasibility via CP defect.
 Y=np.diag(np.diag(noise(x)))
 print(name,'diag, |cross|, stripped |cross|, min CP margin stripped, vacuum ports |cross|',
       *['%.7f'%z for z in [C[0,0].real,abs(C[0,1]),abs((C-noise(x)+Y)[0,1]),min(eigvalsh(Y-noise(x,.5))),abs(step(1.75*I,x,.5)[0,1])]])
 # sign of excess vs bath
 for a in [.5,.75,1.75]:
  same(step(a*I,x)-v*I,(a-v)*grams(x))
rng=np.random.default_rng(42)
def contraction(m,n):
 A=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
 return .95*A/norm(A,2)
for n in range(1,6):
 for m in range(1,6):
  for k in range(1,6):
   x=contraction(m,n); y=contraction(k,m)
   same(noise(y@x),step(noise(x),y))
   same(step(noise(np.eye(m)/2),y),step(noise(y),np.eye(k)/2))
   same(noise(y@x),np.eye(k)*v-y@x@(np.eye(n)*v)@adj(y@x))
print('125 rectangular triples passed')
r=sqrt(.5)
for v2 in (.75,1.25):
 Y=step(noise(r*I),r*I,v2)
 print('bath two, added variance vs single',v2,round(Y[0,0],6),noise(r*r*I)[0,0].round(6))
# Relate complex attenuation, conditional path phase and integer count
for n in (1,2,10,100):
 z=np.exp((-.3+.7j)/n)
 q=0
 for i in range(n):
  q=q*abs(z)**2+v*(1-abs(z)**2)
 same(q,v*(1-np.exp(-.6)))
 print('subdivision',n,*['%.7f'%t for t in ((z**n).real,(z**n).imag,q)])
# Forecast held-out phase drift from transmission after calibrating one bath.
# Scalar power .5; eta=.1. Photon occupation u-.5 in this convention.
for u in [.5,.75,1.75]:
 print('symmetric input, output and quiet at eta=.1',u,(u+v)/2,round(1/(1+.1*((u+v)/2-.5)),8))
