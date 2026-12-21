"""Synthetic two-arm evaluator. Independent acceleration and action integrals."""
from math import exp,log,atan2,cos,sin
from itertools import product
import numpy as np
from scipy.integrate import quad
from flint import arb as A,ctx
ctx.prec=180
def fmt(x):return x.str(11,radius=False)
phi=.02685443775
def H(t): return (1+t)*(-t).exp()
def diff(z,s):return (H(s*z)-H(2*s*z))/z**2
# phase derivative along a line between consecutive scale laws is a weighted mean
# with weights bounded by c and 1/c relative to the cloud.
l,u=A(91)/100,A(109)/100
width=A('0.02685443775')*A('1.005')/l**2
c=A('.999')
assert width.cos()>c
for strength in [A('.005'),A('.00001')]:
 lo=strength*(8*c*diff(u,1)-diff(u,2)/c)/7
 hi=strength*(8*diff(l,1)/c-c*diff(l,2))/7
 assert lo>0
 print('complex C outward guard with c=.999 endpoints (printed rounded)',*[fmt(i) for i in (strength,lo,hi)])
 if strength>A('.001'):assert lo>A('.00147')
 else:assert hi<A('.000004')
# Finite envelope: normalized triangle convolved with a uniform delay [-e,e].
# Shift clock origin to pulse center. Support [-e,2+e].
def triangle(u,e):
 if not e:return max(0.,1-abs(u-1))
 def p(u):return max(0,u+e)**2-max(0,u-e)**2
 if u>1:u=2-u
 return max(0,(p(u)-2*p(u-1))/(4*e))
def twoarm(x,b,s,alpha,e,check=False):
 points=sorted(set([j+d for j in range(3) for d in [-e,e]]))
 def val(u):
  w=triangle(u,e)
  r=1+x*u
  if w<1e-12:return 0.
  d=b*w
  # Potential difference, normalized to the same reference phase
  def V(z):return (1+alpha*exp(-s*z))/z
  if not check:return (V(r-d)-V(r+d))/(2*b)
  # Line integral of local force instead, to avoid cancellation
  def force(t):
   z=r+t*d
   return (1+alpha*(1+s*z)*exp(-s*z))/z**2
  return w*quad(force,-1,1,epsabs=1e-12)[0]/2
 return quad(val,points[0],points[-1],points=points[1:-1],epsabs=1e-11,epsrel=1e-11)[0]
def test(t):return (8*t[0]-9*t[1]+t[2])/7
def angle(vals,p):
 return atan2(sum(w*sin(phi*a) for a,w in zip(vals,p)),sum(w*cos(phi*a) for a,w in zip(vals,p)))/phi
if __name__=='__main__':
 print('mass multiplier, fractional pulse halfwidth, alpha, law, P1 P2 P4 C (normalized)')
 largest=0.
 for m,e,a in product((1,2),(0,.005),(0,.00001,.005)):
  curves=[]
  for x in [-.04,0,.04]:
   t=[]
   for s in [1,2,4]:
    y=twoarm(x,.003/m,s,a,e)
    z=twoarm(x,.003/m,s,a,e,True)
    largest=max(largest,abs(y-z))
    t.append(y)
   curves.append(t)
   print(m,e,a,x,*['%.10f'%i for i in t],'%.10f'%test(t))
   assert abs(test(t))<1e-8 if a==0 else test(t)>0
  for p in [[.5,0,.5],[.25,.25,.5]]:
   t=[angle(col,p) for col in zip(*curves)]
   print(m,e,a,p,*['%.10f'%i for i in t],'%.10f'%test(t))
   if a==.005:assert test(t)>.00147
 assert largest<1e-10
 print('all 108 action vs acceleration pairs within 1e-10')
