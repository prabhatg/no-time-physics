from fractions import Fraction as F
from flint import arb as A
import z3 as z
x,y,a,b,c,d,t,j,r=z.Reals('x y a b c d t j r')
def no(label,*args):
    s=z.SolverFor("QF_NRA")
    s.add(*args)
    assert s.check()==z.unsat
    print(label,'unsat')
no('moment compensation',y>x,x>0,c*(y-x)==x,(1+c)*x!=c*y)
no('stress per inverse weight',t>a,a>0,r>0,r*r*t==t-a,j==2*r,b==r**3/6,12*t*b!=j*(t-a))
no("positive shift survives and one extra copy suffices", x>=z.RealVal(".013"), a>=-z.RealVal(".011"), a<=z.RealVal(".000002"), z.Or(x+a<=0,5*(x+a)>6*x))
# Scale ratio lower bounds and signed compensation for all allowed masses and pins.
M=F(54*10**9,510000)
assert 4*M*M<10**11
assert F(200*10**9,510000)**2<10**12
assert F(12,17)*F(10**28,510999)**2>10**39
R=10**4
lam=(sum(F(1,R**i) for i in range(6))+F(5*10**12,10**34))/(R-1)
assert lam<F(1,9000)
C=(F(101,100)/F(9999,10000))**5
assert C<F(11,10)
d=F(1,100)*(1+2*lam)*C
# First five bins all have at least one factor |1-R_j/R_i| >= 9999.
rise=max(d/F(9999),F(1,100)*lam*C)
import flint
flint.ctx.prec=128
Z=4*A.pi()*A("137.036")
w=10*A(".999").sqrt()*A(10).log()/Z
assert w>A(str(d)) and w/5>A(str(rise))
assert d<F(11,1000) and rise<F(2,10**6)
print("lambda < 1/9000, absolute change < 0.011, positive increase < 0.000002")
print("mass per bin lower",w.str(15))
L=4/(15*Z)+1/A(160000)
c=8/A("137.036")*(99*L).sqrt()
assert 101*c<1
print("k=5 modified L c relative gap caps",*[v.str(15) for v in (L,c,c/(1-c))])
