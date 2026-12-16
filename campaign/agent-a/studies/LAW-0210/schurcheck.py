import sympy as S
from z3 import Reals,SolverFor,unsat
s,p,d,a,u,t,x,y,H,z,v,g=Reals('s p d a u t x y H z v g')
def test(label,*args):
 q=SolverFor('QF_NRA');q.add(*args);assert q.check()==unsat;print(label,'unsat')
test('low Yukawa bound',p>=0,a>0,u>0,(p*p+a*a)*u*u>(p*p+a*a)*(p*p+(a+u)**2))
test('medium mass',p>=0,H>0,u>=0,u<=H,2*H**2<u*u+H*H)
test('high tail',p>0,a>0,u>=0,u>=a,p*p+a*a>p*p+(a+u)**2)
test('weighted Schur',x>=0,y>=0,d>0,g>0,2*x*y*d*g > x*x*g*g+y*y*d*d)
test('relativistic lower',s>=0,p>=0,s*(s+2)==p*p,s<p-1)
test('Hardy trial',p>=0,s>=0,s*(s+2)==p*p,2*s>p*p)
test('Kato threshold',u>0,x>0,z>0,v>0,x*z==4*u,v*u>0,x*z*v*u>4*u*u*v)
# Fourier transforms of Yukawa convolutions with both trial weights:
# differential consistency of the squared-denominator identity.
p,a,u=S.symbols('p a u',positive=True)
assert S.simplify(-S.diff(S.atan(p/(a+u))/p,a)/(2*a)-1/(2*a*(p*p+(a+u)**2)))==0
print('exact derivative verified')
