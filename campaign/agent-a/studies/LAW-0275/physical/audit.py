"""Proof checks for a prescribed dust test geometry and short-time linear carrier."""
import sympy as s
import z3 as z
from math import comb

u=s.symbols('u', real=True)
shell=u**3*(1-u)**8
V=s.integrate(shell,(u,0,1))
q=s.Rational(1,8)
f=s.integrate(shell,(u,0,q))/V
assert (1-q)**3>s.Rational(1,2) and V==s.Rational(1,1980)
assert f==sum(comb(12,i)*q**i*(1-q)**(12-i) for i in range(4,13))
print("Dust V / (4 pi A^4 eta^12/3)",V)
print("near pair innovation lower, relative to independent pair",f,round(float(f),9))

def prove(title,conditions,expected=z.unsat):
    solver=z.Solver()
    solver.add(*conditions)
    result=solver.check()
    assert result==expected
    print(title,result)

a,b,c,d,j=z.Reals('a b c d j')
prove('equal pressure keeps contrast',[c-a==j,d-b==j,c-d!=a-b])
prove('unequal pressures evade',[c-a==j,d-b==0,j>0,c-d!=a-b],z.sat)
h,r,p=z.Reals('h r p')
prove('uniform impulse with regular expansion',[h>0,r!=0,r+3*h*p==0,3*h*p==0])
# Unit contrast variance at t1. At t2 the old numerator and independent
# new shell have relative variances 1,15. The a^3 / V prefactor shrinks by 4.
gain=z.Real('gain')
prove('no predictor from retained contrast beats innovation',
      [(gain-z.Q(1,4))**2+z.Q(15,16)<z.Q(15,16)])
weight=s.Rational(4,16)
print('disjoint variance, covariance, innovation, conserved residual',
      weight**2*16,weight,weight**2*15,(weight-1)**2+weight**2*15)
x,y,o,t=z.Reals('x y o t')
prove('shared mean density and pressure', [o>0,x+y==r,o*y-x==p,
    z.Or((1+o)*y!=r+p,(1+o)*x!=o*r-p)])
k,T,C,S=s.symbols('k T C S',positive=True)
E=(1+C**2)*S/C**2*(1-s.cos(C*k*T))
P=C**2*E-(1+C**2)*S
# cos(kx) energy and pressure amplitudes, sin(kx) momentum amplitude
J=-E.diff(T)/k
assert s.simplify(E.diff(T)+k*J)==s.simplify(J.diff(T)-k*P)==0
assert E.subs(T,0)==J.subs(T,0)==0 and E.subs(k,0)==J.subs(k,0)==0
assert E.subs(S,0)==J.subs(S,0)==P.subs(S,0)==0
for c0 in [s.Integer(1),s.Rational(1,2)]:
    vals=[s.simplify((a/S).subs({T:2*s.pi/k,C:c0})) for a in (E,J,P,E+3*P)]
    print("speed E/S J/S P/S (E+3P)/S",c0,*vals)
