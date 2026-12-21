"""Integrate the blurred delay trace with independently varied widths, signed gain cancels."""
from math import exp,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import k1,zeta
from flint import arb as A,ctx
ctx.prec=160
P=A.pi()
def out(*x):
 print(*[f'{q:.9g}' if not isinstance(q,str) else q for q in x])
def bound():
 b=3*(1-(-A(1)).exp())/(16*A(1).exp()*P.sqrt())
 assert b>A('.0245') and 11*(-A(10)).exp()<A('.0005')
 out('certified drop, tails',float(b),11*exp(-10),21*exp(-20))
for x in [.5,1,2]:
 m=quad(lambda y:2*exp(-y*y)*x*sqrt(y)*k1(x*sqrt(y))/sqrt(pi),0,12,epsabs=2e-13,epsrel=2e-13)[0]
 out('Laplace x M',x,m)
bound()
target=zeta(3)/(64*pi*pi)
out('SJ original corrected upper',2*target,target,pi/(2*sqrt(24*23040)))
data=np.genfromtxt('trials.tsv',names=True,missing_values='NA')
sel=data[(data['expected']==512)&(data['mass']==0)&(data['e']==1)]
for m in [target*2,target]:
 out('SJ mean se relative miss',sel['SJ'].mean(),sel['SJ'].std(ddof=1)/sqrt(len(sel)),1-sel['SJ'].mean()/m)
 assert abs(sel['SJ'].mean()/m-1)>.1
s=1e4
D=sqrt(24)/(pi*sqrt(s))
def trace(R,w,t,offset=0,sharp=False):
 # Integrate t^j G(t-Z,r) dt. Split at each causal front and stretch by the local cone width.
 gains=[2,-.7,1.2]
 J=np.zeros(3)
 for dr in np.vstack([np.eye(3),-np.eye(3)])*sqrt(3)*w:
  r=np.linalg.norm([R,0,0]+dr)
  for delay in [offset-t,offset+t]:
   for i,k in enumerate([1,3,5]):
    if sharp:z=(r+delay)**k/r
    else:
     a=1/(2*r*sqrt(s*pi/24))
     z=quad(lambda y:(r+delay+a*y)**k*exp(-(s*pi/24)*(a*y*(2*r+a*y))**2),0,min(28,(3.2-r-delay)/a),epsabs=1e-13,epsrel=1e-13)[0]*a
    J[i]+=gains[R-1]*z/12
 A1=J[1]/J[0]
 return A1,J[2]/J[0]-A1**2
for w,t,b,drift,sharp in [(.04,.03,0,0,False),(.02,.03,0,0,False),(.04,.01,0,0,False),(.04,.03,0,0,True),(.04,.03,.002,0,False),(.04,.03,0,.003,False)]:
 (a,u),(c,v),(g,z)=[trace(r,w+(r-1)*drift,t,b,sharp) for r in [1,2,3]]
 h=(v-u)/12
 d=a-1-3*h
 out('w t offset drift sharp h D A2err A3 B3 A3err B3err',w,t,b,drift,int(sharp),h,d,c-a-3,g,z,g-a-8,z-u-32*h)
 if b==drift==0:
  assert abs(d-(0 if sharp else D))<.01*D and abs(g-a-8)+abs(z-u-32*h)<1e-10
  assert abs(z-36*h-6*h*h-4*t*t*d-(pi/2-1)*d*d+6*w**4+10*t**4)<1e-10
tail=((A('3.2')-A('.03'))**2-(3+A(3).sqrt()*A('.04'))**2)**2*P*10000/24
assert tail>516
out('tail exponent nominal',float(tail))
out('conditional detector D, s, h',D,s,.04**2+.03**2)
