from fractions import Fraction as F
import z3 as z

def exclude(label,*args):
    S=z.SolverFor('QF_NRA')
    S.add(*args)
    ans=S.check()
    print(label,ans)
    assert ans==z.unsat

# Scaled coordinates S=1/s^2, Y=s y, Z=s z, D=s(u0-s).
S,Y,Z,D=z.Reals('S Y Z D')
base=[0<S,S<=1,D>0,0<=Z,Z<=Y,D*(2+D*S)==1+S*(Y*Y+Z*Z)]
exclude('whole cusp bounds',*base,Y+Z<=D,z.Or(Y+Z>F(1,2),D>1))
exclude('rectangle in chamber',*base,Y>=F(1,16),Y<=F(1,8),Z<=F(1,16),D<Y+Z)

# Exact size-bias normalizers for primary law
from math import factorial
def moment(k):
    return F(factorial(k+2)*factorial(6-k)*252, factorial(9))
assert moment(0)==1
I=1/(moment(2)+moment(4))
print('ordinary intensity primary',I)
assert I==F(5,7)
# Positive sharp powers near the cone, before the Haar cutoff
for a,b in [(F(2),F(2)),(F(5,2),F(1))]:
    qc=1+(a+1)/(4-b)
    qr=(a+1)/(a-1)
    qd=1+2/(a+2*b-3)
    cost=[a+b-4,2-a,4-a-2*b]
    print('exponents, count cutoff, one-step cutoff, two-step necessary cutoff',a,b,qc,qr,qd)
    print('count, single-row and repeated-chain second-moment integrand powers',*cost)
    assert qc>2 and qr>2 and (qd>2)==(a!=2)
# Can both ordinary count and two-hop variance be finite at b>=2?
a,b=z.Reals('a b')
exclude('count and repeat variance with b>=2',a+b>3,a+2*b<5,b>=2)
# Best common power q for pure power laws: compare b<=1 and b>=1
# count q<1+(a+1)/(4-b), one-hop q<(a+1)/(a-1) if a>1,
# two-hop q<1+2/(a+2b-3) if a+2b>3.
for q in [F(11,5),F(20,9)]:
    s=z.Solver()
    s.add(a>-1,b>=0,a+1>(4-b)*(q-1),a+1>(a-1)*q,2>(a+2*b-3)*(q-1))
    r=s.check()
    print('necessary joint power test',q,r)
    assert r==(z.sat if q==F(11,5) else z.unsat)
