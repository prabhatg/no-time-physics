from fractions import Fraction as Q
from math import factorial, comb
from flint import arb as A
import z3
# Integral y^(2k) a^n dy, a=(1-y²)/4
def m(k,n):
    return sum((-1)**j*comb(n,j)*Q(1,2*k+1+2*j) for j in range(n+1))/4**n
N=50
p=[(m(1,n)-2*m(0,n)+Q(n,2)*m(0,n-1))*(-24)**n*(1-Q(4,4**n))/factorial(n) for n in range(2,N+1)]
D=N-2
bern=[sum(p[i]*Q(comb(k,i),comb(D,i)) for i in range(k+1)) for k in range(D+1)]
err=Q(10*6**51,factorial(51))+Q(24*6**50,factorial(50))
integral=sum((1-Q(1,24**(i+1)))*p[i]/(i+1) for i in range(D+1))/24
print('minimum Bernstein coefficient, scaled error, integral, residual margin')
for x in [min(bern),err,integral,integral-err/24-Q(5,24)]:print(A(str(x)).str(10))
assert min(bern)>err
assert integral-err/24-Q(5,24)>Q(37,1000)
w,n,b,p=z3.Reals("w n b p")
s=z3.SolverFor('QF_NRA')
s.add(n>=0,w>=4,n+w*z3.RealVal('.24067')==b*p,b>0,p>0,b<=z3.RealVal('1.849')*z3.RealVal('1.01'),p<=z3.RealVal('.444')*z3.RealVal('1.01'))
assert s.check()==z3.unsat
print('four massless vectors already exclude joint fit',s.check())
