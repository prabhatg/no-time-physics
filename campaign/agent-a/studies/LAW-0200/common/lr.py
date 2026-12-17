from flint import arb as A,ctx
from z3 import *
ctx.prec=150
def check(name,*args):
 s=SolverFor('QF_NRA');s.add(*args)
 assert s.check()==unsat
 print(name,'unsat')
a,b,v,w=Reals('a b v w')
check('imaginary part',a>=0,b>w,v>=0,w>=0,a-b>=v-w,a*b<=v*w)
check('antiderivative',a>0,b==1+a*a,5*a**4*b-5*a**6!=5*a**4)
check('unit substitution',a>0,b==1+a*a,(a*a/b)**2/b**1 != a**4/(1+a*a)**3)
check('radial integral',5*v==1,5*w==0,v-w!=RealVal('0.2'))
for t in [A(1)/4,A(1)/8,A(1)/16]:
 v=(t/2).sinh()/(t/2)
 assert v<A('1.003')
 print(int(float(1/t)),int((v*10**10).ceil().unique_fmpz()))
