"""Symbolic derivatives. Cartesian fluctuations use units of f."""
from sympy import symbols, I, expand, conjugate, diff, hessian, diag, simplify, sqrt, Rational as R
from z3 import Reals, SolverFor, unsat, sat
u,b,a,p,x,y,g,d,Q,zeta,alpha,beta=symbols('u b a p x y g d Q zeta alpha beta', real=True)
S=(u+b+I*(a+p))/2
T=(u-b+I*(p-a))/2
J=4*S*T
def sq(z):return z*conjugate(z)
A,B,C=symbols('A B C')
W=C*(1-(4*A*B)**2)
V=sum(sq(diff(W,n).subs({A:S,B:T,C:(x+I*y)/sqrt(2)})) for n in [A,B,C])
coords=[u,a,b,p,x,y]
sub={v:0 for v in coords[1:]}
S0=expand(V)
assert S0.subs(sub).expand()==expand((1-u**4)**2)
assert all(diff(S0,t).subs({b:0,p:0,x:0,y:0})==0 for t in [b,p,x,y])
assert expand(sq(S)+sq(T)+sq((x+I*y)/sqrt(2))-sum(k*k for k in coords)/2)==0
H=hessian(S0,coords).subs(sub)/32
c=u*u*(1-u**4)/4
assert simplify(H-diag(u*u*(7*u**4-3)/4,-c,c,u*u*(3+u**4)/4,u**6,u**6)).is_zero_matrix
print('cold diagonal',list(H.subs(u,1).diagonal()))
for i in [1,2]:
    print('radial coupling f/m^2',coords[i],diff(H[i,i],u).subs(u,1))
Kcorrection=sq(1-J**2)*4*(sq(S)-sq(T))**2
assert expand(diff(Kcorrection,b,b).subs(sub)/32-u**2*(1-u**4)**2/4)==0
Vlift=16*Q*sq(S-conjugate(T))*(1+zeta*(2*(sq(S)+sq(T))-1))
assert expand(Vlift.subs({b:0,p:0}))==0
mb=expand(H[2,2]+diff(Vlift,b,b).subs(sub)/32)
assert expand(mb-c-Q*(1+zeta*(u*u-1)))==0
assert diff(mb,u).subs(u,1)==2*Q*zeta-1
for z in [0,1]:
    ratio=(1-2*z*R(1,16))**2*sqrt(1-4*R(1,16))
    print('soft width ratio Q=1/16 zeta',z,ratio,round(float(ratio),9))
L=(b+I*a)/sqrt(2)
tr=hessian(expand((g+I*d)*L**2+(g-I*d)*conjugate(L)**2),[b,a])
assert tr.trace()==0 and tr[0,0]**2==tr[1,1]**2
print('real cubic Hessian',tr)
def check(label,expect,*cs):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    r=s.check()
    print(label,r)
    assert r==expect
j,k,h,r,s,w,mu,t,v=Reals('j k h r s w mu t v')
check('third F-flat product',unsat,j*j-k*k==1,2*j*k==0,k*k+(j*j-1)**2!=0)
check('opposite orbit path through imaginary axis at zero cost',unsat,j==0,(1-j*j+k*k)**2+4*j*j*k*k<1)
check('supersymmetric width contrast',unsat,r+s==0,r*r!=s*s)
check('global crossing negative',unsat,h>1,h*h*(1-h**4)>=0)
check('stabilized h<=2^.25 q=1/4 zeta=1',unsat,h>0,h**4<2,h*h*(1-h**4)+h*h<=0)
check('unprotected amplitude shifted',sat,mu==1/16,t==1,s==1,r==-1+2*mu*t,s*s!=r*r)
check('decay cancellation below threshold within positive family',unsat,mu>=0,4*mu<1,t>=0,t<=1,2*mu*t==1)
check("complex PQ linear product keeps origin Hessian zero",unsat,r*r+s*s>0,v*v+w*w>0,r*v+s*w==0,r*w-s*v==0)
