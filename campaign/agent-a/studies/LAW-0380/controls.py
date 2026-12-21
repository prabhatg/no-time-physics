import math as m
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from flint import arb as A,ctx
from dilation import twoarm,test,phi
ctx.prec=180
def show(*a):
 print(*[('%.10g'%float(x) if not isinstance(x,str) else x) for x in a])
def B(x):
 return (m.log1p(x*x/(1+2*x)))/(x*x) if x else 1.
def cloud(s):
 return quad(lambda t:B(t*s),.01,.07,epsabs=1e-13)[0]/.06
y,z=cloud(1),cloud(-1)
x=brentq(lambda x:y*B(-x)-z*B(x),.01,.07)
g=y/B(x)
show('uniform point-representation, gain',x,g)
for sign in [1,-1]:
 for scale in [1,2]:
  error=cloud(sign/scale)/(g*B(sign*x/scale))-1
  show("sign,R factor fixed T,error",sign,scale,0 if abs(error)<1e-12 else error)
  if scale==2:print("miss exceeds 0.1 percent",abs(error)>.001)
# Stratified detection attack. Near and far weights stay the same, only s=2 changes.
hi,lo=[twoarm(x,.003,1,0,0) for x in [-.04,.04]]
D=(hi-lo)*phi
for delta in [1e-4,.01]:
 angle=2*m.atan(delta*m.tan(D/2))
 modulus=m.hypot(m.cos(D/2),delta*m.sin(D/2))
 show('TV, loss, modulus, C',delta,delta/(1+delta),modulus,9*angle/(7*phi))
# finite light: two-atom Fock paths. Each packet shift is fixed by change of excitation.
# First and last pulses pi/2, middle pi. Sum paths at fixed final atoms and field.
def joint(a,b,shared):
 out={}
 for u,v,f,g in product(range(2),repeat=4):
  def history(x,z):return (x,1-2*x,z-1+x)
  h,k=history(u,f),history(v,g)
  lab=tuple(i+j for i,j in zip(h,k)) if shared else h+k
  key=(f,g,lab)
  # first rotation equal, pi exchanges branches, final balanced analyzer
  amp=(-1)**(f*u+g*v)*np.exp(1j*(u*a+v*b))/4
  out[key]=out.get(key,0)+amp
 prob=np.zeros((2,2))
 for (f,g,_),v in out.items():prob[f,g]+=abs(v)**2
 assert abs(prob.sum()-1)<1e-12 and np.max(abs(prob.sum(0)-.5))<1e-12
 return prob[0,0],prob[0,0]+prob[1,1]-prob[0,1]-prob[1,0]
for shared in [True,False]:
 for a,b in [(0.,0.),(.4,.1),(.4+phi,.1+phi),(.4+phi,.1)]:
  p,c=joint(a,b,shared)
  assert abs(c-(m.cos(a-b)/2 if shared else 0))<1e-12
  show('shared='+str(shared)+' a,b,P00,parity',a,b,p,c)
for n in [1,2,10,69,70]:
 cc=np.sin(np.arange(1,n+1)*m.pi/(n+1))*m.sqrt(2/(n+1))
 show('chain length, adjacent coherence',n,sum(cc[1:]*cc[:-1]))
# Projection noise at parity zero. Differential, equal prepared pairs at each scale.
for strength in [.001,3.32e-6]:
 n=(2*m.sqrt(146)/(7*phi*strength))**2
 show('target C, required pairs per scale for unit SNR',strength,n)
for s in [1,2,4]:
 omega=m.pi/(2e-5*s)
 show('scale, square mirror upper envelope at 8 cm/s',s,omega**2/(omega**2+(1.61e7*.08)**2))
show('linear tidal coefficient rad, allowed s^4 residual at s=1 rad',1.61e7*3e-6*.2*.1**2,.001*phi*7/120)
# Cones with common rate. Upper bounds via interval boxes, known reference and independent counts on disjoint regions.
# Arbitrary simultaneous deviations of each of two marginal counts <= .2% of its own mean.
for t,r in product([A(1),A('1.04')],[A('.8'),A('.84')]):
 area=t*t
 overlap=(t-r/2)**2
 for scale in [1,2]:
  both=overlap*scale**2
  full=area*scale**2
  tb=(full*A('1 +/- .002')).sqrt()
  rb=2*(tb-(both*A('1 +/- .002')).sqrt())
  et=abs(tb/(t*scale)-1).upper()
  er=abs(rb/(r*scale)-1).upper()
  assert et<A('.01') and er<A('.01')
  show('T,R,scale,T and R fractional bounds',t,r,scale,et,er)
# Use exact Chernoff inequality 2 exp(-mu delta^2/3) for each marginal, four readings
show('four-readout failure bound, density 1e8',8*m.exp(-.58**2*1e8*.002**2/3))
