from mean import *
def show(name,*args):
 print(name,*[x.str(14) for x in args])
def excess(z):
 return 1/F(4*z)-4/F(z)+3
def root(g,goal):
 l=A('1e-4');r=A(3)
 for _ in range(64):
  m=(l+r)/2
  if g(m*m)>goal:r=m
  elif g(m*m)<goal:l=m
  else:break
 assert g(l*l)<goal<g(r*r)
 return l.union(r)
k=root(F,A('1.01'))
v=root(excess,A('.05'))
show('1% k L, paired inverse k L, ratio',k,v,v/k)
assert abs(k-A('.0652038379215'))<A('1e-13')
for q in [k,2*k,v]:
 z=q*q
 show('k L, F, paired F, paired inverse',q,F(z),F(4*z)-4*F(z)+3,excess(z))
for e in [A(1),A('.25')]:
 h=e.sqrt().sqrt()
 show('epsilon, 1% and paired k/n^1/4, paired ratio on old six-group coincidence',e,k*h,v*h,v*h/A('.0652038379215'))
# high precision quadrature of positive representation via inner t-integral y e^-y e^(-b/y) dy
# equals 2 b K₂(2√b). Non-rigorous independent check.
from scipy.integrate import quad
from scipy.special import kv
import math
def inv(x):
 def fun(w):
  b=x*x*w/(4*math.sqrt(math.pi/24))
  return 2*w*math.exp(-w*w)*(1-2*b*kv(2,2*math.sqrt(b)))
 v,e=quad(fun,0,12,epsabs=2e-15,epsrel=2e-13)
 return 4/math.sqrt(6)*v/(x*x)
for q in (k,v):
 x=float(q)
 a=inv(x);b=inv(2*x)-4*a+3
 assert abs(a-float(1/F(q*q)))<1e-10 and abs(b-float(excess(q*q)))<1e-10
 print('numerical inverse and paired',round(a,10),round(b,10))
