from flint import arb as A,ctx
from z3 import *
ctx.prec=180
for d in (4,8):
    x=2+8*A.pi()**2*d
    lo=x-A(1)/10**20
    b=2*A.pi()*(-lo/2).exp()
    assert 0<b<A(1)/10**20
    t=(x*10**10).floor().unique_fmpz()
    assert lo*10**10>int(t)
    print(d,int(t),int(t)+1)
x,y,z=Reals('x y z')
S=SolverFor("QF_NRA")
# d[2 u-log(1+u²)]/du >= 0 after clearing denominator for u>=0
S.add(x>=0,2*(1+x*x)-2*x<0)
assert S.check()==unsat
print('log bound',S.check())
