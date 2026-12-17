"""Traceless covariant relative field, including velocity and charge controls."""
from fractions import Fraction as F
import math as m
import sympy as s
import z3 as z

X,Y,Z,L,C=s.symbols('X Y Z L C', real=True)
P=C*((X+Y)**2+4*Z**2+L*(X*Y-Z**2))
def zero(e):
    assert s.cancel(e)==0
def deg(e,n):
    return e.expand().coeff(eps,n)
zero(4*P-2*sum(q*P.diff(q) for q in (X,Y,Z)))
zero(P.subs(L,0)-C*((X+Y+2*Z)**2+(X+Y-2*Z)**2)/2)
V,W,g,h,l,eps=s.symbols('V W g h l e')
# Two gradients with spatial components along x,y, plus temporal V,W.
gram={X:(V**2-g**2)/2,Y:(W**2-h**2-l**2)/2,Z:(V*W-g*h)/2}
delta=P.diff(L).subs(gram)
for q in [V,W,g,h,l]:
    zero(delta.diff(q).subs({g:0,h:0,l:0}))
zero(delta.subs({g:0,h:0,l:0}))
# General metric including shift. A,B,D are metric contractions of covectors p,t.
A,B,D,j=s.symbols('A B D j')
zero((X*Y-Z**2).subs({X:A,Y:j**2*A,Z:j*A}))
# A second field exactly proportional to the first plus an arbitrary perturbation.
zero((X*Y-Z**2).subs({X:A,Y:j**2*A+2*eps*j*B+eps**2*D,Z:j*A+eps*B})-eps**2*(A*D-B**2))
# No first variation in chi and hence no mixing with phi or metric fluctuations.
field=P.subs({X:A,Y:eps**2*D,Z:eps*B})
zero(deg(field,1))
zero(deg(field,2)-C*((2+L)*A*D+(4-L)*B**2))
for q in (A,B,D):
    zero(deg(field.diff(q),1))
# Local orthonormal frame. g=0, h spatial gradient of chi. V is clock rate.
Q=P.subs(gram).subs({g:0,l:0})
scale={W:eps*W,h:eps*h}
t00=V*Q.diff(V)+W*Q.diff(W)-Q
base=C*V**2/4
zero(deg(Q.subs(scale),2)-base*(6*W**2-(2+L)*h**2))
zero(deg(t00.subs(scale),2)-base*(18*W**2-(2+L)*h**2))
dV=-eps**2*(6*W**2-(2+L)*h**2)/(6*V)
fixed=lambda p:p.subs(scale).subs(V,V+dV)
zero(deg(fixed(Q.diff(V)),2))
zero(deg(fixed(t00),2)-base*(6*W**2+(2+L)*h**2))
zero(Q.diff(V,2).subs({W:0,h:0})-3*C*V**2)
zero(Q.diff(W,2).subs({W:0,h:0})-3*C*V**2)
# Charge and normalized local stress checked exactly.
print('traceless, independent-field limit, collinearity, mixing, kinetic and charge identities passed')
print('L, c_chi squared, fixed-rate and fixed-charge gradient energy in C V^2/4')
for lam in [0,-4,-2,4,10]:
    print(lam,F(2+lam,6),-2-lam,2+lam)
print('Z3',z.get_version_string())
def query(name,expect,*claims):
    a=z.SolverFor('QF_NRA')
    a.set(timeout=10000)
    a.add(*claims)
    result=a.check()
    print(name,result)
    assert result==expect
    if result==z.sat:
        M=a.model()
        assert all(z.is_true(M.eval(f,model_completion=True)) for f in claims)
        print(sorted((str(k),str(M[k])) for k in M))
v,c,k,d,b,x,f,fp,fpp=z.Reals('v c k d b x f fp fpp')
# K=6CX and gradient G=(2+lambda)CX. Equal K at fixed timelike clock.
common=[c>0,v>0,2*x==v**2,k==6*c*x,d==(2+b)*c*x]
query('positive kinetic forced',z.unsat,*common,k<=0)
query('negative gradient',z.sat,*common,b==-4,k==6,d<0)
query('independent stable gradient',z.unsat,*common,b==0,d<=0)
query('superluminal characteristic',z.sat,*common,b==10,k==6,d>k)
query('positive full quadratic energy forbids imaginary speed',z.unsat,*common,d>=0,f*k==d,f<0)
# Single field, exact trace identity differentiated in X.
query('one field with identity',z.unsat,x>0,2*f==x*fp,fp==x*fpp,fp>0,fp+2*x*fpp!=3*fp)
query('one point trace alone',z.sat,x==1,f==1,2*f==x*fp,fp+2*x*fpp<0)
p=F('.0086543123993')
ys=[F(1),F('1.003')]
r=1-2*p
x0=p/r*sum(y**3-1 for y in ys)
s0=F('13.1779289617')
U=[x0+3*y*y-3*y for y in ys]
der=[6*y-3+2*u/y for u,y in zip(U,ys)]
load=[3*p*y*y/r for y in ys]
xp=-4*sum(o*u/a for o,u,a in zip(load,U,der))/(1+sum(o/a for o,a in zip(load,der)))
print('leaf, rho/(M^2 s), lapse, |frequency| local and hub, |frequency|/H_leaf')
for i,(y,u,a) in enumerate(zip(ys,U,der)):
    N=y-(4*u+xp)/a
    rho=p*u/y**2
    assert rho>0 and N>0
    omega=1/(m.sqrt(3)*float(y))
    print(i,*['%.10g'%v for v in [rho,N,omega,N*omega,omega*y/m.sqrt(s0*x0/3)]])
# u=k eta/sqrt(3). Normalized chi'(0)=1 in u variable.
def solve(sign,u,n):
    z0,v0=0.,1.
    dt=u/n
    for _ in range(n):
        k1,l1=v0,-sign*z0
        k2,l2=v0+dt*l1/2,-sign*(z0+dt*k1/2)
        k3,l3=v0+dt*l2/2,-sign*(z0+dt*k2/2)
        k4,l4=v0+dt*l3,-sign*(z0+dt*k3)
        z0+=dt*(k1+2*k2+2*k3+k4)/6
        v0+=dt*(l1+2*l2+2*l3+l4)/6
    return z0,v0
print('L, u/pi, displacement, derivative, maximum integration error (512/1024)')
for u in [m.pi/2,m.pi]:
    for sign in [1,-1]:
        truth=(m.sin(u),m.cos(u)) if sign>0 else (m.sinh(u),m.cosh(u))
        errors=[max(abs(a-b) for a,b in zip(truth,solve(sign,u,n))) for n in [512,1024]]
        assert max(errors)<1.e-8
        print(0 if sign==1 else -4,u/m.pi,*['%.10g'%x for x in truth+tuple(errors)])
assert m.sinh(m.pi/2)>2 and abs(m.sin(m.pi))<1.e-8
print('homogeneous control: identical unit linear drift across both models at k=0')
