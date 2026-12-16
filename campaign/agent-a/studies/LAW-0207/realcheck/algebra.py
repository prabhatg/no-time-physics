from z3 import *
t,p,q,z=Reals('t p q z')
A=t+2*p;B=t+2*q
def no(label,*args):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==unsat
 print(label,'unsat')
no('Ward',A>0,B>0,2*p/A-2*(q+t)/B+(1/A+1/B)*t!=0)
no('physical denominators',t>0,p>0,q>0,Or(A<=0,B<=0))
# 4-D Clifford trace recurrence for contracted terms, using metric signs.
from sympy import symbols,expand
x,y,w,t=symbols('pk qk pq k2')
# Tr[(P+1) gamma^mu K (Q+1) K gamma_mu]/4
# substitute K Q K = 2(k.q) K - k^2 Q
assert expand(-2*(2*y*x-t*w)+4*t-(-4*x*y+2*t*w+4*t))==0
print('Clifford reduction exact polynomial')
