"""Adversarial survival check. Independent variable log cone volume, conformal moment ODE."""
import numpy as np
from paths import initial,N,amps
def check(j,r):
 rng=np.random.default_rng(1234567+j*1000+r)
 U=rng.standard_normal(N)
 m0,m1,m2,m3=initial()
 m0,m1,m2=[v*np.ones(N) for v in (m0,m1,m2)]
 a=np.full(N,1/1100)
 count=hit=dead=0
 g=np.exp(-.5/r)
 s=np.sqrt(-np.expm1(-1/r))
 for i in range(80*r):
  if not len(a):break
  D=amps[j]*U/(3*np.sqrt(4*np.pi*m3/3))
  h2=.3*a+.00009+D*a**4
  live=h2>0
  dead+=np.count_nonzero(~live)
  # d eta / d log x = m3 / (3 m2)
  b=m3/(3*r*m2)
  nexta=a+b*np.sqrt(np.maximum(0,h2))
  done=nexta>=1
  stay=live & (~done)
  V=g*U+s*rng.standard_normal(len(U))
  if done.any():
   w=(1-a[done])/(nexta[done]-a[done])
   u=np.exp(-w/(2*r))*U[done]+np.sqrt(-np.expm1(-w/r))*rng.standard_normal(len(w))
   t=amps[j]*u/(3*np.sqrt(4*np.pi*m3*np.exp(w/r)/3))
   count+=np.count_nonzero(t>-.30009)
   hit+=np.count_nonzero((t>=.6)&(t<=.8))
   dead+=np.count_nonzero(t<=-.30009)
  m2,m1,m0=(m2+2*b*m1)[stay],(m1+b*m0)[stay],(m0+b*a**4)[stay]
  m3*=np.exp(1/r)
  a=nexta[stay];U=V[stay]
 assert count>=hit and count+dead+len(a)==N
 print(j,r,count,hit,dead,len(a),flush=True)
if __name__=='__main__':
 print('A-index, steps/log-volume, survived, target, died, censored')
 for j in (0,2):
  for r in (8,32,128):check(j,r)
