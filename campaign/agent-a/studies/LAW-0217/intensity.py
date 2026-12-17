from fractions import Fraction as F
from math import gcd
from sympy import mobius, totient, divisors
import z3
from constants import A,C0,Hopen,openC,raw,pr
def chi(k):
    return (0,1,0,-1)[k%4]
def residues(n):
    m=2*n
    counts=[0]*m
    for a in range(m):
        counts[(a*a)%m]+=1
    bins=[1]+[0]*(m-1)
    for sign in [1,-1,-1,-1]:
        bins=[sum(bins[(i-sign*j)%m]*v for j,v in enumerate(counts)) for i in range(m)]
    assert sum(bins)==m**4
    return F(bins[0],m**4)
def D(n):
    return sum(F(chi(q)*int(totient(q)),q*q) for q in divisors(n))
def P(n):
    return sum(F(int(mobius(k)),k**3)*D(n//k) for k in divisors(n))
for n in range(1,41):
    assert 2*n*residues(n)==D(n)
    assert P(n)>0 and sum(P(n//k)/k**3 for k in divisors(n))==D(n)
print('Exact shear residues and primitive inversion verified 1..40')
print('First 8 primitive sheet strengths',*[str(P(i)) for i in range(1,9)])
# finite rational check on factorial clock inversion and consecutive-pair count
R,C,T,p=z3.Reals('R C T p')
M=p*R*T*T
W=p*p*R*C*T**3*2
S=z3.Solver()
S.add(2*C*M*M!=R*T*W)
assert S.check()==z3.unsat
n=z3.Int('n')
S=z3.Solver()
S.add(n>=0,z3.If(n>1,n-1,0)-z3.If(n>2,n-2,0)!=z3.If(n>=2,1,0))
assert S.check()==z3.unsat
print('Factorial inversion (T denotes squared duration, volume constant absorbed), second-neighbor subtraction unsat')
pi=A.pi()
lam=A.const_catalan()*16/(pi**3*A(4).zeta())
hard=lam*15/4
op=lam*4
flag=op*(openC-C0*Hopen)*pi**2/576
pr('lambda hard open',lam,hard,op)
pr('hard raw clock coefficient, onset coefficient',2*raw/hard,16*pi*pi*(lam/2)/45)
pr('open perfect flag coefficient, T=.5 probability, offers per flag clock and arm',flag,flag/64,1024/(9*flag),25600000/(497601*flag))
assert 0<flag<8
assert A(1)<hard<A(2)
from constants import rho,M3,M2
pr('actual stress, ratio at unit chart',rho,hard/rho)
for m in (1,2):
    ell=(hard/(m*rho)).root(4)
    h=ell/A(2).sqrt()
    q=(32/h)**2
    # residual M2/q - J >= M3 / q(q+1) since 0<=t<=1
    lower=M3/(q*(q+1))
    pr('rate multiplier, length, chord, Q, deficit, envelope required for half deficit, relative to M2/h^-2',
        A(m),ell,h,q,lower,lower*A(31).exp()/2,lower*A(31).exp()/(2*M2*h*h))
