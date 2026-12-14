"""Eliminate the three active non-H coordinates of the leading scalar."""
import sympy as s
import z3
H,y,alpha,beta,d1,d2,d3,dH,c=s.symbols('H y alpha beta d1 d2 d3 dH c',real=True)
Q=s.Matrix([[-3*y*y/2,0,0],[0,-273*y*y/550,111*y/275],[0,111*y/275,-54/s.Integer(275)]])
assert s.factor(Q.det())==27*y**4/275
b=s.Matrix([y*y*H**2+alpha*H+d1,d2,d3])
L=-Q.inv()*b
assert not any((Q*L+b).applyfunc(s.cancel))
P=s.factor(beta*H**2+dH*H+c-(b.T*Q.inv()*b)[0]/2)
assert s.expand(P).coeff(H,4)==y**2/3
print('eliminated polynomial',s.collect(s.expand(P),H))
p=s.expand(P.subs({y:1,alpha:0,beta:0,d1:0,d2:0,d3:0,dH:18,c:0}))
assert p==H**4/3+18*H
print('mixed specialization',p)
print('resultant with derivative',s.resultant(p,p.diff(H),H))
print('discriminant',s.discriminant(p,H))
a,b0,g=s.gcdex(p,p.diff(H),H)
assert g==1 and s.expand(a*p+b0*p.diff(H))==1
print('Bezout coefficients',a,b0)
# An undetermined constant cannot be dropped at a different point.
for offset,target in [(0,z3.unsat),(None,z3.sat)]:
    x,u=z3.Reals('x u')
    t=z3.SolverFor('QF_NRA')
    t.add(x**4+54*x+3*u==0,4*x**3+54==0)
    if offset is not None:t.add(u==offset)
    print('multiple real root, offset',offset,t.check())
    assert t.check()==target
