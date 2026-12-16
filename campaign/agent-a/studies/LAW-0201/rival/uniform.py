from sympy import prod,Rational as R
from z3 import Reals,RealVal,Or,SolverFor,unsat
# Clear the arbitrary-x denominators, then compare symbolic interpolation identity
# at a unisolvent grid of shifts and T. Degree <=8 in h, T and x.
Z=[1,R(3,2),2,3,4,6,8,16]
X=[0,R(1,4),1,-R(9,16),-R(39601,40000),R(1,64),R(1,16),64]
def D(z):return prod(z+x for x in X)
for t in range(32,41):
 for h in range(9):
  nodes=Z+[t]
  w=[-D(z+h)*prod(R(t-a,z-a) for a in Z if a!=z) for z in Z]+[D(t+h)]
  assert sum(w)==prod(t-z for z in Z)
  for x in range(9):
   assert sum(m*prod(v+h+x for v in nodes if v!=z) for m,z in zip(w,nodes))==sum(w)*D(-x)
print('729 exact interpolation grid identities')
a,b,c,d,h,t=Reals('a b c d h t')
def test(*args):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==unsat
for z,r in zip(Z,X):
 k=4 if z==16 else 1
 num=a-RealVal(str(r))
 den=k*(a+h+RealVal(str(z)))
 test(a>=0,h>=0,Or(num>den,num< -den))
test(a>=0,h>=0,t>0,c>=0,b<=4*c,b>=0,c>0,b*t>4*c*(a+h+t))
test(t>0,t==a*a,a>0,c>0,c<=t/a,b*t<=4*c,b*a>4)
print('bounded half-axis factor and vanishing absolute change unsat')
