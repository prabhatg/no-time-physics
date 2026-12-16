from z3 import *
from sympy import symbols,Matrix,eye,simplify
def check(name,*args):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==unsat
 print(name,'unsat')
a,b,d,s,t,z=Reals('a b d s t z')
D=lambda x:x-d
N=lambda x:(x-a)*D(x)-b*b
K=lambda x:N(x)/D(x)
A=1+b*b/(D(s)*D(t))
H=a+b*b/D(s)+b*b/D(t)+d*b*b/(D(s)*D(t))
check('Schur divided difference',s!=d,t!=d,(t-s)*A!=K(t)-K(s))
check('mass insertion',s!=d,t!=d,s*A-H!=K(s))
check('two pole orthogonality',s!=d,t!=d,s!=t,N(s)==0,N(t)==0,A!=0)
check('forward support',s==a+b+d,s-a-b-d!=0)
check('scalar shift',s!=t,z!=0,z*s-t*z==0)
x,y,a,b,d=symbols('x y a b d')
C=Matrix([[d,b],[b,a]])
J=Matrix([[0,1],[-1,0]])
B=J*C-C*J
assert B==B.T and B.trace()==0
assert simplify(B*B-((d-a)**2+4*b*b)*eye(2))==eye(2)*0
assert simplify(C*B+B*C-C.trace()*B)==eye(2)*0
print('off-diagonal insertion identities')
