from guard import X,S,D
from fractions import Fraction as F
from flint import arb as A,ctx
import sympy as sy
import z3 as z

v=sy.Symbol('v')
w=v*(1-v)
W=sum(S)*(1-2*v)**2+sum(D)*8*w
assert sy.integrate(W,(v,0,1))==150
assert sy.integrate(w*W,(v,0,1))==25
assert sy.integrate(2*W*sy.log(v),(v,0,1))==-300
s1=sum(s*x for s,x in zip(S,X))
d1=sum(d*x for d,x in zip(D,X))
assert (s1+4*d1)/3==216 and (6*s1+16*d1)/12==252
print('exact W moments 150,25,-300,216,252')
def exclude(name,*args):
    solver=z.Solver()
    solver.add(*args)
    assert solver.check()==z.unsat
    print(name,'unsat')

a,b,h,q,g,t,s=z.Reals('a b h q g t s')
exclude('threshold density shortage',a>=0,a<=1,b>=0,b*b==1-a,
        z.Or(2*b*b*b<2-3*a,b*(2+a)<2-2*a))
exclude('tail comparison',t>0,s>=t,q>0,t*(s+q)>(t+q)*s)
exclude('loss of 13 lambda',h>0,16*h<=1,q>0,q<=1,g>=z.Q(196,100),
        150-252*h-150*(2-g)-216*h-25*(4+h*q)<=13)
ctx.prec=120
assert A.const_euler()+A(4).log()>A('1.96')
print('Arb gamma+log(4) > 1.96')
