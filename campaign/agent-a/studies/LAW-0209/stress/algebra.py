from z3 import *
import sympy as S
x,c,a=Reals('x c a')
f=1+a*(1-x*x)/2
g=(1-x*x)**2*(x*x-c)
for sign in [-1,1]:
 s=SolverFor('QF_NRA')
 s.add(x>=0,x<=1,c>0,c<1,a>0,f+sign*g<=0)
 assert s.check()==unsat
 print('strictly positive radial quotient',sign,'unsat')
x,a,c=S.symbols('x a c')
u=S.Function('U')(x)
D=lambda y:S.diff(y,x)
p=u/x
V=D(D(u))/u-a*a
W=x*(u*D(D(D(u)))-D(u)*D(D(u)))
assert S.simplify(x*u*u*D(V)-W)==0
# Divergence of radial kinetic stress, radial and angular eigenvalues.
rr=D(p)**2-p*(D(D(p))+2*D(p)/x)
tt=-D(p)**2-p*(D(D(p))+2*D(p)/x)
assert S.simplify(D(rr)+2*(rr-tt)/x+p*p*D(V))==0
print('local divergence and weighted force exact')
