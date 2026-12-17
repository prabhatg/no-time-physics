import phase as p
from scipy.optimize import brentq
from flint import arb as A,ctx
import numpy as np
a=p.initial(274)
I=np.fft.fftfreq(48)
mask=np.sign(np.where(I[:,None]==0,I[None,:],I[:,None]))
def state(t):return a*np.exp(1j*mask*t)
def diff(t):return p.audit(state(t))[-1]-p.audit(-state(t))[-1]
alpha=brentq(diff,0,np.pi,xtol=1e-14)
print('alpha',alpha,flush=True)
for bits in [128,192]:
 ctx.prec=bits
 # The continuous spatial mean equals this 48-grid mean by bandwidth.
 z=np.argwhere((mask==1)&(a[0]!=0))
 modes=[(int(i),int(j),A(float(a[0,i,j].real)),A(float(a[0,i,j].imag))) for i,j in z]
 cos=[(2*A.pi()*j/48).cos() for j in range(48)]
 sin=[(2*A.pi()*j/48).sin() for j in range(48)]
 # rotate all positives as a single complex spatial field
 xy=[]
 for x in range(48):
  for y in range(48):
   T=U=A(0)
   for i,j,b,c in modes:
    k=(x*i+y*j)%48
    T+=b*cos[k]-c*sin[k]
    U+=b*sin[k]+c*cos[k]
   xy.append((2*T,-2*U))
 def odd(t):
  C=t.cos();S=t.sin()
  return sum((2*q**3*(A('-.79944')+q*q*(A('.056')+q*q*A('.8'))) for m,n in xy for q in [m*C+n*S]))/48**2
 left=odd(A(alpha)-A('1e-10'));right=odd(A(alpha)+A('1e-10'))
 assert left*right<0
 print(bits,'gap sides',left.str(9),right.str(9),flush=True)
with open('balanced.log','w') as p.hist:
 p.initial=lambda seed:state(alpha)
 u=p.run(274,144,0)
 v=p.run(274,144,1)
 print('contrast',max(abs(v-u)))
