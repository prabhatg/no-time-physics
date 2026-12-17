from flint import arb as A,ctx
from scipy.integrate import quad
from scipy.optimize import brentq
from math import exp,expm1,pi,sin,cos,erfc,sqrt
import numpy as np
ctx.prec=170
def show(name,*args):print(name,*[A(x).str(10) for x in args])
h=1/(A(2).sqrt()*A.pi())
c=h/(8*A(54).sqrt())
show('low band trace/M2K2, floor coeff and Q/K to unit',h,c,1/c)
for r in (2,10,100,1000):
 show('Q/K, var lower, metric rms lower',r,A(r)**6/54,c*r)
# Independent low-frequency integration, covariance by light-cone overlap,
# including the squared-sine necessary-condition statistic without its closed form.
def g(x):return (-expm1(-x))**3
def F(x):return quad(g,0,max(0,x),epsabs=1e-14)[0]
U=brentq(lambda u:4*pi/3*F(u)-.12911,0,1,xtol=5e-15)
def C(u):return F(U-u)/F(U)
def I(y):return quad(lambda t:C(t)*cos(y*t),0,U,epsabs=1e-14)[0]
B=4*quad(lambda t:C(t)*exp(-4*t),0,U)[0]
s=1/(3*sqrt(.12911));H=2.152898449e-18
print('independent cone U I0 B',*(f'{x:.9f}' for x in (U,I(0),B)))
assert abs(U-.7262260397)<1e-10 and abs(I(0)-.1662899446)<1e-10 and abs(B-.4238010186)<1e-10
for d,y0 in ((1,4.680602441e-9),(2,.0001773498008)):
 w=lambda t:2*sin(pi*t/d)**2/d
 def product(u):return quad(lambda t:w(t)*w(t+u),0,d-u)[0]
 var=2*s*s*quad(lambda u:C(u)*product(u),0,U)[0]
 tail=erfc((1+pi**2/(4*d*d))/sqrt(2*var))/2
 print('duration tail',d,'%.9g'%tail)
 assert abs(tail/y0-1)<1e-8
# Large-y limit from boundary slope. Cross-check the closed transform.
for f in (.001,.003):
 y=2*pi*f/H
 asd=sqrt(16*s*s*H**3*g(U)/(F(U)*y*y))
 print('high-frequency asymptote',f,'%.9g'%asd)
 assert abs(asd*f/8.486254654e-45-1)<1e-8
# Unit shell integral for each sheet, ratio to conservative floor.
for r in (2,10,100,1000):
 ratios=[]
 for inv in np.linspace(-.99,.99,101):
  if abs(inv)<1e-12:continue
  start=sqrt(max(0,inv))
  end=sqrt((1+inv)/2)
  low=quad(lambda w:2*pi*sqrt(max(0,w*w-inv)),start,end,epsabs=1e-13)[0]
  high=quad(lambda q:2*pi*q**6/(9*inv**2*sqrt(q*q+inv)),r,2*r)[0]
  ratios.append(high/low*54/r**6)
 assert min(ratios)>1
 print('shell grid minimum ratio to floor',r,'%.5f'%min(ratios))
show('half wavelength longitudinal transverse isotropic',3/A.pi()**2,-3/(2*A.pi()**2))
# Cartesian rays with two orthogonal polarizations each.
R=sum(np.diag([int(i!=j) for j in range(3)])*(-1 if i==0 else 1) for i in range(3))
assert np.array_equal(R,np.diag([2,0,0]))
print('six axis half wavelength',R.diagonal()/2)
