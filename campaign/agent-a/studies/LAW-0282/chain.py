"""Exact transfer at unit monomer mass and integrated Spin(4) links."""
from itertools import product
from math import factorial as f
import sympy as s
from flint import arb as A,ctx
ctx.prec=152
L,K,x=s.symbols('L K x',real=True)
R=s.Rational
# squared dimensionless couplings are named p (volume) and q (curvature)
p,q=s.symbols('p q',nonnegative=True)
w={(0,0,0,0):s.Integer(1),
   (1,1,0,0):R(4*12,900)*q,
   (1,1,1,1):R(16*24,2*120**2)*p+R(3*16*144,900**2)*q**2,
   (2,1,1,0):R(8*4*216,900**2)*q**2,
   (2,2,0,0):R(8*8*10*360,24*30**4)*q**2}
def T(inc,k):
    row=0
    for a in product(range(3),repeat=3):
        d=a+(k,); h=tuple(sorted(d,reverse=True))
        if h in w and sum(d)<=4-inc:
            row+=w[h]*f(4-inc)/f(4-inc-sum(d))/s.prod(f(v) for v in d)
    return s.expand(row)
M=s.Matrix(3,3,T)
def audit():
    print('activity',w)
    print(M)
    print('char',s.collect(M.charpoly(x).as_expr(),x))
    print('det',s.factor(M.det()))
    print('minor',s.factor(sum(M[i,i]*M[j,j]-M[i,j]*M[j,i] for i,j in [(0,1),(1,2),(0,2)])))
    for n in (1,2,3): print('chain',n,s.expand((M**n)[0,:].dot(s.ones(3,1))))
if __name__=='__main__':audit()
