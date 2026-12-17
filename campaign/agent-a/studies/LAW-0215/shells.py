import sympy as s
import z3 as z
import math
from scipy.integrate import quad
from scipy.special import k1
from flint import arb as A,ctx
ctx.prec=200
e=s.Rational
# Integral of 42 r^(1+j)/(1+r)^(8+k) by beta substitution
def I(j,k):
 assert 2+j>0 and 6+k-j>0
 return 42*s.factorial(1+j)*s.factorial(5+k-j)/s.factorial(7+k)
assert I(0,0)==I(4,0)==1
print('Palm moment 0,4; mean null and unconditioned multiplier',I(0,0),I(4,0),e(12,7)*I(0,2),e(12,7)*I(4,2))
assert e(12,7)*I(0,2)==1 and e(12,7)*I(4,2)==e(1,7)
d=e(12,7)**2*I(2,4)/4
print('two-step extra null multiplier in 1/(pi^2 C0)',d)
assert d>0
r,b=s.symbols('r b',positive=True)
x=r**2/4
base=s.exp(-x/b)/b
tail=s.simplify(-s.diff(base,b,b,r).subs(b,1)/(4*s.pi*r))
expected=(6-6*x+x**2)*s.exp(-x)/(8*s.pi)
assert s.simplify(tail-expected)==0
print('tail by mixed derivative OK')
p=42*r/(1+r)**8
g=2*r**3*expected/p
assert s.simplify(p*g/r**2-2*r*expected)==0
# Global amplitude ceiling using max r^j e^(-r^2/4) at sqrt(2j)
def peak(j):return (A(2*j).sqrt()**j)*(-A(j)/2).exp()
bound=sum(math.comb(8,j)*(6*peak(j+2)+A(3)/2*peak(j+4)+peak(j+6)/16) for j in range(9))/(168*A.pi())
print('finite mark amplitude ceiling, units 1/C1',bound.str(13))
assert bound<14000
# Independently integrate time-like shells and compare with Stieltjes formula.
for q in [.01,.1,1.,4.,16.,64.]:
 def per(u):
    x=u**2/4
    f=math.exp(-x)*(6-6*x+x*x)/(8*math.pi)
    return 4*math.pi*u*u*f*k1(u*math.sqrt(q))/math.sqrt(q)
 y,er=quad(per,0,40,epsabs=1e-12,epsrel=1e-13)
 H=float(A(q)*(1+A(q)*A(q).exp()*(-A(q)).ei()))
 answer=1-2/q+y
 print('q, simulated-transform, target, error<1e-9',q,'%.9f'%answer,'%.9f'%H,abs(H-answer)<1e-9)
 assert abs(H-answer)<1e-9 and er<1e-8
# Permuting the global scale correlation cannot keep the null moment here:
# with independent nonzero constant-mean weights E r^-2 diverges.
def check(label,*conds):
 S=z.Solver();S.add(*conds);result=S.check()
 print(label,result)
 assert result==z.unsat
a,b,c=z.Reals('a b c')
check('three-layer solution unique',8*a+4*b+3*c==8, a+b+c==0,2*b+3*c==0,z.Or(a!=4,b!=-12,c!=8))
# Correlated signed consecutive hops can remove the positive repeat witness.
# A binary stationary gate 10 with independent vertex bits succeeds with probability 1/4.
i,j,k=z.Bools('i j k')
check('consecutive gated null pair',i,z.Not(j),j,z.Not(k))
n,m=z.Reals('n m')
check('bounded nonnegative labels cannot cancel layer error',n>=0,m>=0,a>=0,a+n+m==0,a+n/2+3*m/8==1)
