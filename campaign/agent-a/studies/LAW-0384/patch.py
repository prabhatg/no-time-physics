"""Exact continuum geometry, interval arithmetic and oscillator checks."""
from flint import arb as A,ctx
import sympy as s
from math import log,pi,sqrt,ceil
from scipy.stats import norm
import numpy as np
ctx.prec=180
t,z=s.symbols('t z',real=True)
for a in [1+t,(1+t)**2,1/(1-t/2)]:
 W=s.integrate(6*t*(1-t)*a**4,(t,0,1))
 h=s.factor((a.subs(t,0)*a.subs(t,1))**2/W)
 x=A(int(h.p))/int(h.q)
 print('W H2 H',W,h,x.sqrt().str(12))
 assert x>0 and x<=1
for a in [1+t,(1+t)**2]:
 J=s.factor(s.integrate(a**2,(t,(1-z)/2,(1+z)/2))/z)
 f=a.subs(t,(1+z)/2)**2;g=a.subs(t,(1-z)/2)**2
 assert s.simplify((z*J).diff(z)-(f+g)/2)==0
 W=s.integrate(6*t*(1-t)*a**4,(t,0,1))
 E=s.integrate(3*(1-z**2)*(f+g)**2/8,(z,0,1))
 O=s.integrate(3*(1-z**2)*(f-g)**2/8,(z,0,1))
 assert W==E+O
 print('J even odd',J,E,O)
def osc(w):
 return s.Matrix([[1,1/w],[-w,1]])/s.sqrt(2)
for u,v in [(1,2),(2,1)]:
 S=osc(s.Integer(v))*osc(s.Integer(u))
 print('forward' if v==2 else 'reversed',S,'cross',(S*S.T)[0,1],'n',(s.trace(S*S.T)-2)/4)
 assert S.det()==1 and S[0,1]==s.Rational(3,4)
q=norm.ppf(.9)+5
print('two-arm repeats per arm',ceil(2*(q/.75)**2),'single',ceil((q/.75)**2))
# Empirical closures of the continuum and sampling-only interpretations.
d=np.genfromtxt('trials.tsv',names=True)
for i in range(3):
 y=d[(d['host']==i)&(d['r']==32000)]
 print('host, mean inferred redshift, mean H, mean mass',i,*['%.7g'%y[n].mean() for n in ('redshift','H03','mass')])
# Exploratory evidence for actual finite aperture under alternative layer-response
# priors. Synthetic calibration with fresh independent Poisson channel errors.
# Compare conditional on frozen geometry using the first doubling challenge.
from scipy.integrate import quad
from scipy.special import comb, factorial
from numpy.polynomial import Polynomial
from math import exp
p,q=1.5,3.
F=4*p*q/sqrt(pi)
coeff=[]
for j in (0,2,4):
 def f(u):
  b=min(u,1-u)
  return 96*comb(4,j)*(p+(q-p)*u)**(4-j)*(q-p)**j*b**(j+3)/((j+1)*(j+3))
 coeff.append(quad(f,0,1,points=[.5])[0])
def count(x):return x*x*Polynomial(coeff)(1-x/(.25*sqrt(pi*32000/24)))
def layer(j):
 return F/2*quad(lambda x:exp(-count(x))*count(x)**j/factorial(j),0,2)[0]
y=np.genfromtxt('channel.tsv',names=True)['raw'].mean()
b=layer(0)
var=F*F*(b/F)*(1-b/F)/(8192*32)
base=norm.logpdf(y,b,sqrt(var))
for j in range(7):
 if j:var+=(layer(j)-b*comb(2*j,j)/4**j)**2
 dr=norm.logpdf(y,b,sqrt(var))-base
 print('degree logBF cost-adjusted-delta',j,'%.8g %.8g'%(dr,2*j-2*dr))
print('conditional clock, independent annual units',ceil(((5+norm.ppf(.9))*4.313782504/22.07750210)**2))
