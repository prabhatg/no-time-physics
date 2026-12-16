from boundary import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import sqrt,log
from fractions import Fraction as Q
def y(t):return Q(t-4,t-2)
def mix(t,a,b):return (y(b)-y(t))/(y(b)-y(a))
def read(s,t):return (t-4)/(A(t)+s)
def solveG(f):
 l=A('1.001');h=A('1.05')
 for i in range(72):
  u=(l+h)/2
  if f(u)>0:l=u
  else:h=u
 assert f(l)>0 and f(h)<0
 return l.union(h)
s=A('1.01');target=(m(-s).real-385)/(10*(1+s))
l=A(5)/7
threshold=target*(4+s)/(2+target*(2+s))
other=l+(target-read(s,9))*(1-l)/(1-read(s,9))
out('critical ratio and open mean limits',target,other,threshold)
j=mix(16,9,64)
assert j*y(9)+(1-j)*y(64)==y(16)
w=A(j.numerator)/j.denominator
def diff(u):
 return m(-u).real-385-10*(1+u)*(w*read(u,9)+(1-w)*read(u,64))
v=solveG(diff)
print('mixture weight at 9',j)
out('one level vs mixture',root(385,16),v)
assert root(385,16)>s>v
def Fr(e,r):
 # incoming solution at real positive energy, with its leading constant normalized to one
 k=C(0,A(e).sqrt());a=1-1/k;x=2*k*r
 u=a.gamma()*(-x/2).exp()*x*x.hypgeom_u(a,2)
 d=mr(e,r)*u
 l=(F(e,385,16).real-m(e).real)/m(e).imag
 return (d.real+l*d.imag)/(u.real+l*u.imag)
for i in (4,6,8):
 r=1/A(10)**i
 b=Fr(1,r);d=(b-Fr(4,r))/3
 assert d>0
 for t in [9,16,64]:
  v=solveG(lambda u:mr(-u,r).real-b-d*(u+1)*read(u,t))
  out('fit '+str(i)+' t '+str(t),b,d,v,v-root(385,t))
# Independent inward ODE shooting at radius 1e-8. Relative scale cancels.
def inward(s):
 k=sqrt(s)
 def f(x,Y):return [Y[1],(s-2/x)*Y[0]]
 u,v=solve_ivp(f,(36,1e-8),[1.,-k+1/(36*k)],method='DOP853',rtol=2e-13,atol=2e-15).y[:,-1]
 return v/u+2*log(1e-8)
for t in [9,16,64,10000]:
 v=brentq(lambda s:inward(s)-385-10*(s+1)*(t-4)/(s+t),1.005,1.015,xtol=1e-14)
 assert abs(v-float(root(385,t,A('1e-8'))))<1e-10
 print('independent numerical fit',t,round(v,9))
