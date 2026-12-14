"""Reduction on transverse axis 3. Exact polarization transfer and signed mass test."""
from spectrum import *
p,q,r=s.symbols('p q r',real=True)
T=s.Matrix([[p,q,0],[q,-p,0],[0,0,0]])
D=full(T,r)
t=[6,5];g=[7,2];m=[11,10];v=[0,1,3,4,8,9]
eq(D.extract(t+g+m,v),s.zeros(6))
eq(D.extract(t,t),s.zeros(2));eq(D.extract(g+m,g+m),s.zeros(4))
B=D.extract(t,g);C=D.extract(t,m)
eq(B,2*T[:2,:2]/rt)
eq(C,rt*r*B*s.diag(-1,1))
eq(B*B.T,4*(p*p+q*q)*I(2)/3)
eq(C*C.T,3*r*r*B*B.T)
print('tensor to gravity and matter scalar pairs',B,C)
print('vector outputs zero, arbitrary p and q, power ratio 3*rho^2')
# Rival with identical eigenvalues, shifted sign only on one physical overlap
R=I(12);R[11,11]=-1
eq((R*D*R).extract(t,m),rt*r*B)
# Two unequal gradients break the 4D equality.
J=s.Matrix(2,2,s.symbols('a:d'))
assert (B*J*J.T*B.T).subs(dict(zip(list(J),[1,0,0,2]))).subs({p:1,q:0})==s.diag(s.Rational(4,3),s.Rational(16,3))
# Exploratory charged line count and mass readout
a,b,y=s.symbols('a b y')
roots=[3*a,2*a+b,a+2*b,3*b]
c=s.expand(s.prod(w+3*y for w in roots)).coeff(y,2)
assert s.expand(c-9*(11*(a+b)**2+10*a*b))==0
print('lines in each ruling',9*(11+10))
x,y=s.symbols('x y',positive=True)
G=-s.hessian(s.log(x*y*(x+y)),[x,y])
u=s.Matrix([x,y])
H=G.inv()-u*u.T/3
direction=H*s.Matrix([1,1])/(x+y)
F=s.factor(3*(direction.T*G*direction)[0])
# Normalize delta phi = 1. Along incoming plus, delta t = sqrt(3)*direction.
d=rt*direction
L=s.Matrix([d[0]/x,d[1]/y])-s.ones(2,1)/(2*rt)
ref=(L[0]+L[1]+(x*L[0]+y*L[1])/(x+y))/3
assert s.cancel(ref+1/(2*rt))==0
mass=s.factor((L[0]-L[1])/(-rt/2-ref))
assert s.cancel(mass**2-3*F*(2-F))==0
print('flux and signed mass slope',F,mass)
for X,Y in [(1,1),(2,1),(1,2),(3,1)]:
    print('shape',X,Y,'F, S',F.subs({x:X,y:Y}),mass.subs({x:X,y:Y}))
assert mass.subs({x:2,y:1})==-s.Rational(9,14)
# Dressed species. d log(mi/mKK) per d sigma with sigma = phi/sqrt(3).
K=[s.cancel((w+rt/2)*rt).subs({x:2,y:1}) for w in L]
assert K==[s.Rational(9,7),s.Rational(9,14)] and K[0]/2==K[1]
print('undressed d log(mi/mKK)/d sigma',K,'equal KK and rest terms in first probe give zero numerator')
