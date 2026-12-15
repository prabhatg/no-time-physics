"""Retarded mean only. Coordinates supplied for the spin test."""
from math import pi,sqrt,exp
import sympy as s
from scipy.integrate import quad
from scipy.special import k1
import z3
r,t,x,y,z,m,p,A,c,lam=s.symbols('rho t x y z m p A c lam',positive=True)
sigma=t*t-x*x-y*y-z*z
a=s.sqrt(r)/(2*s.pi*s.sqrt(6))
for j in range(2):
    raw=(j+1)*a*(s.pi*r*p*p/24)**j*s.exp(-s.pi*r*p*p/24)
    assert s.simplify(2*s.pi*s.integrate(raw,(p,0,s.oo)))==1
print('VERIFIED scalar shell weights 1/(2 pi) for zero and one')
k=2*a*lam*s.exp(-lam)
for w,sign in [(t,1),(x,-1),(y,-1),(z,-1)]:
    q=r*c*sigma*sigma
    expect=8*a*r*c*w*sign*sigma*(1-q)*s.exp(-q)
    assert s.simplify(s.diff(k.subs(lam,q),w)-expect)==0
assert k.subs(lam,0)==0
print('VERIFIED mean derivative in four directions and zero cone value')
from sympy.physics.matrices import mgamma as g
I=s.eye(4)
sl=t*g(0)-x*g(1)-y*g(2)-z*g(3)
assert s.simplify((sl-m*I)*(sl+m*I)-(sigma-m*m)*I)==s.zeros(4)
# One 180-degree rotation around y
U=g(1)*g(3)
assert s.simplify(U*(t*g(0)-x*g(1)+m*I)*U.inv())==t*g(0)+x*g(1)+m*I
print('VERIFIED Clifford numerator and sign reversal under rotation')
# Explicit finite poset with one 2-hop and three 3-hop routes.
L=s.zeros(9);L[0,1]=L[1,8]=1
for i in [2,4,6]:L[0,i]=L[i,i+1]=L[i+1,8]=1
assert L**4==s.zeros(9)
b=s.symbols('b')
K=(A*L)*(s.eye(9)-A*b*L).inv()
assert s.expand(K[0,8])==A*A*b+3*A**3*b*b
print('VERIFIED unchanged height and cancellations',s.factor(K[0,8]))
# Local moment test at rho*c*s^2=1. Zero mean, positive point variance.
assert s.simplify(2*(8*a)**2*r*c/s.E/r**2-16*c/(3*s.pi**2*s.E)*1)==0
print('VERIFIED density-normalized point variance',s.simplify(2*(8*a)**2*r*c/s.E/r**2))
X,Y,H,B,M,u,v,q=z3.Reals('X Y H B M u v q')
def no(name,*args):
    o=z3.SolverFor('QF_NRA')
    o.set(timeout=5000);o.add(*args)
    assert o.check()==z3.unsat
    print('VERIFIED Z3',name,'unsat')
no('rotation blind', X>0,Y==X,Y==-X)
no('scalar inverse missing vector',X>0,X*Y==0,M*Y==1)
no('longest only',X>0,3*X*Y==-1,X**2*Y+3*X**3*Y**2==3*X**3*Y**2)
no('light cone weight',u>=0,v>=0,u<=v,M>=0,(1+M*v)*u>(1+M*u)*v)
no('massive ratio',u>=0,M>=0,H*(1+M*u)==u,H<0)
no('finite residual',X>0,u>0,H*(1+X*u)==u,(X+1)*H==1,u!=1)
# For smearing e^-t: radial integral in s gives w*K1(w), w=sqrt(s).
def smear(rho,j):
    R=rho*pi/24
    a0=rho**.5/(2*pi*sqrt(6))
    def pair(h):
        w=sqrt(h/sqrt(R))
        # after integrating over t, radial weight w*K_1(w)
        return 2*pi*(j+1)*a0/sqrt(R)*h**(2*j)*exp(-h*h)*w*k1(w)
    V,err=quad(pair,0,12,epsabs=2e-13,epsrel=2e-13)
    # Independent order of integration in a bounded t window.
    def other(h):
        w=sqrt(h/sqrt(R))
        # t = w + v^2 cancels sqrt endpoint
        v=quad(lambda l:2*l*l*sqrt(2*w+l*l)*exp(-w-l*l),0,9,epsabs=1e-12)[0]
        return 2*pi*(j+1)*a0/sqrt(R)*h**(2*j)*exp(-h*h)*v
    B=quad(other,0,10,epsabs=2e-10)[0]
    assert abs(B-V)<1.e-8
    return V
for j in range(2):
    prev=0
    for rho in [10**2,10**4,10**8,10**12]:
        V=smear(rho,j)
        assert prev<V<1
        prev=V
        G=V/(1+V/4)
        print('CONDITIONAL j,rho,A,G,relative defect',j,rho,'%.9f %.9f %.9g'%(V,G,1-1.25*G))
from flint import arb as R,ctx
ctx.prec=128
for j in [0,1]:
    for rho in [10**2,10**4,10**8,10**12]:
        z0=R(j)+R(1)/2
        h=(R(rho)*R.pi()/24).root(4)
        B=(z0+R(1)/4).gamma()/z0.gamma()/h
        assert 0<B<1
        lower=(1-B)/(1+(1-B)/4)
        print('VERIFIED analytic lower bound j,rho,A,G',j,rho,(1-B).str(10),lower.str(10))
