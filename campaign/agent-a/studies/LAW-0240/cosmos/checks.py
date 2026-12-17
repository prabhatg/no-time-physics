"""Conditional analytic controls, clearly separated from finite-grid frequencies."""
from math import pi, sqrt, exp
import numpy as np
import sympy as s
import z3 as z
from scipy.integrate import solve_ivp
from scipy.stats import beta
from history import shell
def check(label,*cs,expect=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*cs)
    assert (result:=solver.check())==expect
    print(label,result)
D,P,ds,heat,H,J,B,x,A,w,q,u,v,count=z.Reals('D P ds heat H J B x A w q u v count')
check('pure vacuum and separate matter forbid change',P==-D,ds+3*(D+P)==0,ds!=0)
check('physical heat and positive effective density violate phantom',J>0,heat>=0,3*J*(1+w)==4*heat,w< -1)
check('frozen solution local rising density',D>0,B>0,q>0,ds==q*B,ds+3*(D+P)==0,D+P<0,expect=z.sat)
check('lag growing requires negative enthalpy',x>0,B*x>2*A,q>0,ds==q*(B*x-2*A),ds+3*(D+P)==0,D+P>=0)
check('positive-slope interval cannot start from zero under NEC',ds<=0,D<=0,J==D+ds,J>0)
check('averaging variance floor',count>0,u>0,u*count>=v*v,v==1,u*count<1)
# symbolically integrate both Brownian response kernels on deterministic cones
t,x,b=s.symbols('t x b', positive=True)
k=s.sqrt(3)*(x-t)/(3*x**2)
assert s.integrate(k**2,(t,0,x))==1/(9*x)
k=(s.exp(-t/b)-s.exp(-x/b))/(3*b)
v=s.integrate(k**2,(t,0,x))
assert s.limit(v,x,s.oo).simplify()==1/(18*b)
assert s.limit(v/x**3,x,0).simplify()==1/(27*b**4)
m=(1-s.exp(-x))/x
cond=m*((1+s.exp(-x))/2-m)
assert s.series(cond,x,0,5).removeO().expand()==x**2/12-x**3/12+s.Rational(17,360)*x**4
print('kernel variances and shell series exact')
# validate both conditional shell moments vs independent 80-digit integration formula
for scale in [1.e-13,1.e-5,9.99e-4,1.e-3,.1,10.,1000.]:
    h=np.array([scale])
    m1=shell(0,h,0,1,0,1)[0]/sqrt(scale)
    m2=shell(0,h,0,0,1,1)[0]/sqrt(scale)
    qa=float((m-s.exp(-x)).subs(x,s.Rational(str(scale))).evalf(80))
    qb=float(s.sqrt(cond).subs(x,s.Rational(str(scale))).evalf(80))
    assert max(abs(m1/qa-1),abs(m2/qb-1))<2e-8
print('small and large shells conditional mean and deviation checked')
def cone(L):
    def rhs(a,y):
        f=1/sqrt(.3*a+.00009+L*a**4)
        return [a**4*f,y[0]*f,2*y[1]*f,3*y[2]*f]
    sol=solve_ivp(rhs,[0,1],[0.,0.,0.,0.],method='DOP853',atol=1.e-14,rtol=1.e-12)
    assert sol.success
    return 4*pi/3*sol.y[-1,-1]
rho0=2.5e-11/.69991
H=67.4/3.085677581e19*6.582119569e-16
rho1=3*H**2*(2.435e27)**2
for L in [0,.69991]:
    xx=cone(L)
    rms=1/(3*sqrt(xx))
    print('reference offset x rmsD original_eV4 Planck_eV4',*['%.8g'%a for a in [L,xx,rms,rms*rho0,rms*rho1]])
    if L:
        print('ratio mixed original consistent consistent315',*['%.8g'%a for a in (rms*rho0/2.52e-11,rms/.69991,rms/.685)])
print('reference units old, H*=67.4 and dark fraction .685',*['%.8g'%a for a in [rho0,rho1,rho1*.685]])
for i in (0,1,2,3,4,5,6,7,8,9,10):
    lo,hi=(beta.ppf(.025,i,16385-i) if i else 0.,beta.ppf(.975,i+1,16384-i))
    print('fixed row CP95',i,format(lo,'.7g'),format(hi,'.7g'))
