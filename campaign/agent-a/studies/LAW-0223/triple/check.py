from itertools import product
from flint import arb as A, ctx
from math import gcd
import z3 as z
ctx.prec=180
def kill(label,*props):
    s=z.Solver()
    s.add(*props)
    assert s.check()==z.unsat
    print(label,'unsat')
for p in (3,5,7,11):
    def size(d):
        return sum((2*v[0]*v[1]-v[2]**2-v[3]**2+(2*v[4]*v[5] if d==6 else 0))%p==0 for v in product(range(p),repeat=d))-1
    n=size(6)
    l=size(4)
    sign=1 if p%4==1 else -1
    assert n==p**5+sign*(p-1)*p**2-1 and l==p**3+sign*p*(p-1)-1
    assert len({(x*x+y*y)%p for x,y in product(range(p),repeat=2)})==p
    print('p, nonzero null 6/4, frame count',p,n,l,n*p**4*l*p**2)
for k in [1,2,4,8,16,32,64,128]:
    r=sum((x*x+y*y-k*k)%(2*k)==0 and gcd(x,y,k,(x*x+y*y-k*k)//(2*k))==1
          for x,y in product(range(2*k),repeat=2))
    assert r==(2 if k==1 else k)
    print('K, accepted transverse classes modulo 2K',k,r)
# A'=A/s, B'=B/(sK), C'=C/(sK). Heights in units of H.
a,b,c,d,r,t,u=z.Reals('a b c d r t u')
kill('shape support',a>=1,a<=2,2*r>=1,r<=1,2*t>=1,t<=1,u>=t,u<=10,
     3*t*b==u*a,r*a*c==2,u*a*d==6,
     z.Or(4*b<1,b>16,4*c<1,c>16,4*d<1,d>16))
# p=H^r, K=H^t. losses measured in H powers.
kill('summability',r==z.RealVal(13)/16,0<=t,t<=z.RealVal(1)/2,
     z.Or(4-5*r>z.RealVal(-1)/16,8-10*r>z.RealVal(-1)/8,6-8*r>z.RealVal(-1)/2,4*t+12*(r-1)>z.RealVal(-1)/4))
kill('independent marks fail at equal bins',r>z.RealVal(4)/5, 20*r<=14)
# alpha=5/2, h(r)=r. beta exponent near r=0 in the stationary mixture.
kill('global noise',2*a==5,z.Or(a-3<=-1,a+2*(2-a)-2<=-1))
print('mass coefficient ln(2)/64', (A(2).log()/64).str(14))
print('geometric ratio for polynomial-weighted shell bound', (A(2)**(-A(1)/8)).str(14))
from fractions import Fraction
from sympy import mobius,divisors
def chi(i):return [0,1,0,-1][i%4]
s=Fraction(0)
for k in range(1,129):
    a=sum((x*x+y*y-k*k)%(2*k)==0 and gcd(x,y,k,(x*x+y*y-k*k)//(2*k))==1
          for x in range(2*k) for y in range(2*k))
    f=sum(Fraction(int(mobius(j))*int(mobius(m//j))*chi(j),m)*sum(chi(d) for d in divisors(k//m))
          for m in divisors(k) for j in divisors(m))
    assert f==Fraction(a,2*k)
    s+=f
c=A.pi()/(4*A(2).zeta()*A.const_catalan())
C=(2+A.pi()/4)*A('1.5').zeta()**2
assert C<20
print('mean at k<=128, limiting mean, error multiplier', (A(s.numerator)/s.denominator/128).str(12), c.str(12),C.str(12))
