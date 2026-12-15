from fractions import Fraction as F
from math import comb,factorial
from z3 import Real,Or,SolverFor,unsat
p,q=F(1),F(2,3)
v=F(0)
for j in range(101):
    cap=sum(comb(j,2*i)*comb(2*i,i)*4**(j-2*i) for i in range(j//2+1))
    assert p==F(cap,6**j)
    if j:assert p*p*2*j<=1
    v+=F(2,3)*p**4
    p,q=q,((4*j+6)*q-(j+1)*p)/(3*j+6)
assert v+F(1,600)<F(903,1000)
x=Real('x')
u=lambda j:(8*j*j+4*j)/(8*j*j+8*j+1)
s=SolverFor('QF_NRA')
s.add(x>=2,Or((4*x+6-(x+1)/u(x))/(3*x+6)>u(x+1),u(x)**2*(x+1)>x))
assert s.check()==unsat and F(22,27)<F(40,49)
print('central return induction',s.check(),'D0 < .903')
assert sum(F(312,1000)**j/factorial(j) for j in range(8))>F(151,100)*F(903,1000)
assert 2*64*F(312,1000)<40
assert 48*F(15,16)**2>40
assert 2+5+F(40,96)<8
assert 2*128*F(312,1000)>48*F(15,16)**2
print('N<=64 both electric endpoints, N=128 entropy budget insufficient')
