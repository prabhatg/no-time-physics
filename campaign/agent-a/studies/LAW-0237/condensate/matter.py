from math import pi,sqrt,gamma
import numpy as np
from scipy.special import jv
from scipy.integrate import solve_ivp
import sympy as s
from z3 import Reals,SolverFor,sat,unsat,Or
p=.0086543123993
r=1-2*p
c=p/r
M=2.435e27
hb=6.582119569e-16
hc=1.9732698046e-7
T0=.0002348
rho=3*M**2*(100000/3.08567758e22*hb)**2*.120
def show(name,*a):
    print(name,*(f'{x:.9g}' for x in a))
# Primary oscillator test in x=mt, regular Bessel solution.
v=.25
C=2**v*gamma(1+v)
q=lambda x:C*jv(v,x)*x**(-v)
dq=lambda x:-C*jv(v+1,x)*x**(-v)
fac=C*sqrt(2/pi)*2**.75
show('rho0 eV4, amplitude multiplier at H=m by backward WKB',rho,fac)
for tol in [1e-9,1e-12]:
    result=solve_ivp(lambda x,y:[y[1],-1.5*y[1]/x-y[0]],(.0001,200),[q(.0001),dq(.0001)],method='DOP853',atol=tol*.01,rtol=tol)
    err=max(abs(result.y[:,-1]-[q(200),dq(200)]))
    show('ODE absolute error',tol,err)
    assert result.success and err<1e-7
for x in [20,200,2000,20000]:
    show('mt and normalized comoving energy',x,(q(x)**2+dq(x)**2)*(2*x)**1.5/fac**2)
assert abs((q(20000)**2+dq(20000)**2)*40000**1.5/fac**2-1)<.0001
show('odd/even visible tensor couplings and mass ratio',1/sqrt(2*p),sqrt(r/(2*p)),1/sqrt(r))
for m in [.0063,.015,.030]:
    cutoff=(m*m*M*sqrt(p))**(1/3)
    T=sqrt(m*M/(pi*sqrt(106.75/90)))
    a=T0/T*(3.91/106.75)**(1/3)
    g=1/sqrt(2*p)
    q0=sqrt(2*rho)/m
    ini=q0*a**(-1.5)/fac
    tau=hb*80*pi*M*M/(g*g*m**3)
    late=T0/1.e6*(3.91/10.75)**(1/3)
    H=pi*sqrt(10.75/90)*1e12/M
    # Illustrative thermal relativistic relic
    eq=.8
    k=2.701*eq*(3.91/106.75)**(1/3)
    x=1/sqrt(2)
    f=3*x-2*x**3
    y=1+x
    z=x/y
    gmax=3*z-3*z*z-z**3
    Tcap=((2*c*f+gmax)*p*M**2*m**2*30/(pi**2*106.75))**.25
    show('m eV, Lambda MeV, Tref GeV, Tref/Lambda, equal Tcap GeV',m,cutoff/1e6,T/1e9,T/cutoff,Tcap/1e9)
    show('Qini/M, initial strain, initial frozen density/Einstein radiation',ini/M,2*g*ini/M,(ini/M)**2/6)
    show('Q0 eV, present strain, frequency Hz, split Hz',q0,2*g*q0/M,m/(2*pi*hb),m*(1/sqrt(r)-1)/(2*pi*hb))
    show('at 1 MeV H/m, Q/M, strain, rho_osc/rho_rad',H/m,q0*late**(-1.5)/M,2*g*q0*late**(-1.5)/M,rho/late**3/(3*H*H*M*M))
    show('partial lifetime s, particles per reduced de Broglie volume v=.001, thermal v_eq, k=m at onset v_eq',tau,rho/m**4/1.e-9,k/sqrt(k*k+m*m),a*eq/T0)
    assert tau>1e30 and k>m and a*eq/T0<1.e-9
# complement tensor Hessian and background lapse
x,w,A,B,t,d,b=s.symbols('x w A B t d b')
def V(t,d,w):return t+d+w+A*(t*d+t*w+d*w)+B*t*d*w
assert s.expand(V(t,d,b*(1+x)-1)-V(t,d,b*(1-x)-1)-2*x*b*(1+A*(d+t)+B*d*t))==0
y=1+x
z=x/y
f=3*x-2*x**3
g=3*z-3*z*z-z**3
J=1-2*z-z*z
assert s.cancel(f.diff(x)-3*y*y*J)==0
assert s.cancel(g.diff(x)-3*J/y**2)==0
print('complementary tensor and derivative identities exact')
def test(label,*terms,expect=unsat):
    a=SolverFor('QF_NRA')
    a.add(*terms)
    r=a.check()
    print(label,r)
    assert r==expect
x,y,u,c,n,X,W=Reals('x y u c n X W')
test('dual upper bound',x>-1,3*x-2*x**3>0,(3*x-2*x**3)**2>2)
test('regular J range',y>0,u*y==y-1,1-2*u-u**2>0,Or(y<=.29,y>=1.71))
test('positive load equal branch',x>-1,3*x-2*x**3>=0,x<0)
test('n upper condition',x>0,x*x<.5,y==1+x,u*y==x,c>0,c<.009,
     2*c*(3-6*x*x)*x>=4*y*(3*u-3*u*u-u**3))
test('no H=m crossing',X>=0,X<.026,y>.29,X>=3*y*y)
test('no odd overdamping threshold',y>=1,n>0,n<=1,u*y==y-1,W*n==n*(1-u)+(1-n)*(1+u),X>=0,X<.026,X>=3*y*W)
test('equal flat limit',y==1,X==0,W==1,n==1,expect=sat)
# Photons along plus/minus z, remove the common photon energy squared
weight=0
R=np.array([[0,-1,0],[1,0,0],[0,0,0]])
for u in np.eye(3,dtype=int)[:2]:
    for v in np.eye(3,dtype=int)[:2]:
        a=np.outer(u,v)-np.outer(R@u,R@v)
        a=a+a.T
        assert a.trace()==0
        weight+=(a*a).sum()
assert weight==32
print('photon polarization sum in units of (m/2)^4',weight)
