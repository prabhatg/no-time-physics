from fractions import Fraction as F
from math import comb
import sympy as s
import z3
I=s.eye(4)
def J(a,b):
    n=s.Matrix([a,b,0,0])
    return I-4*n*n.T
A=J(1,0)
B=J(-F(1,2),s.sqrt(3)/2)
C=J(-F(1,2),-s.sqrt(3)/2)
assert 2*4*s.trace(A**2)==96
assert -8*8*s.trace(A*B*C)==-768
print("VERIFIED gradient trace coefficients",8*s.trace(A**2),-64*s.trace(A*B*C))
cases=[[1,0],[F(4,5),F(3,5)],[0,F(3,4),F(3,4)],[1,F(1,4),F(1,4)]]
for k in (1,2,8,64,512):
    err=F(k**k,(k+1)**(k+1))
    print("VERIFIED k",k,"per-species bound %.10g"%err,"absolute error amp",2**k-1)
    vals=[]
    for W in cases:
        lower=sum((-1)**(j+1)*comb(k,j)*sum(w**(j+1) for w in W) for j in range(1,k+1))
        assert sum(W)-lower==sum(w*(1-w)**k for w in W)
        assert 0<=sum(W)-lower<=len(W)*err
        vals.append("%.10g"%lower)
    print("VERIFIED lower A B C D",*vals)
p,t,y=z3.Reals("p t y")
def check(name,*args):
    S=z3.SolverFor('QF_NRA')
    S.add(*args)
    r=S.check()
    print("VERIFIED",name,r)
    assert r==z3.unsat
check("two roots",p>=0,t>p,p**2>=y,3*y*t-t**3==3*y*p-p**3)
check("two species formula",3*(p**2+t**2)*(p+t)-(p+t)**3!=2*(p**3+t**3))
