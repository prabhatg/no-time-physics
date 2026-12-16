from flint import arb as A, ctx
from fractions import Fraction as F
from math import gcd
import z3 as z
ctx.prec=192
pi=A.pi()
L=A(2).log()
C0=3/(2*pi*A.const_catalan())
Z=A(19)/4
K=2*C0/Z*(A(3)/2)*(A(15)/4)/4
W=A(3)/2+1/(16*L)
rho2=A(2).zeta()*A.const_catalan()/(A(3).zeta()*pi**3/32)
lower=A(41)/50*K
upper=C0*W*A(4).zeta()**2*rho2
def show(label,*v):
    print(label,*[x.str(12) if isinstance(x,A) else x for x in v])
show("F, W bound, shear sum",2*C0,W,rho2)
show("density constants lower, upper, ratio",lower,upper,upper/lower)
assert upper/lower<10
assert (A(3).zeta()-A(4).zeta())/(2*L)<A('.09')
assert K>lower
one=C0/Z*(A(7)/3)**2
show("one-step cc bounds",one*91/100,C0/Z*A(3).zeta()*(A(7)/3+1/(4*L))**2)
# At a common root, after conditioning on a turn, at most two rays per
# orientation can be exceptional; count all other rays using a union bound.
base=128*4
D=base+128*3*2*A(3).zeta()/(2*L)
M=2*(4+D+D**2)
show("unconditioned degree expectation cap, conditional second cap",D,M)
assert D<1200 and M<3*10**6
for n in [1,4,16,64,256]:
    H=2**(n+2)
    kap=1/(L*(n+1))
    ell=A(2)**(-n-1)
    e=A(2)**(-2*n-24)
    assert e<1/A(H)**2
    assert 2**20*e<ell
    power=n*L/(16*pi*pi*lower*kap)
    short=(8*L-2)/(16*pi*pi*lower*kap)
    peak=1/(4*pi*pi*lower*kap*ell)
    leak=4*e*22*64/ell
    assert leak<A('.01')
    show("n, e, leakage cap, peak, long power cap, short power cap/Q^3",n,e,leak,peak,M*power,M*short)
# Solve exact null-bit and leakage objections.
def impossible(tag,*terms):
    s=z.Solver()
    s.add(*terms)
    result=s.check()
    print(tag,result)
    assert result==z.unsat
B,X,O,E=z.Reals("B X O E")
impossible("miss at declared gap",B>=1,X>=0,z.Or(X==0,X*B>=2),
           z.Abs(O-X)*B<1,z.Xor(X==0,O*B<1))
impossible("bin leakage exceeds one percent",B>0,E>=0,2**20*E<=B,
           4*E*22*64*100>=B)
s=z.Solver()
s.add(B==64,X*B==2,O*B==1,z.Abs(O-X)*B<=1,z.Abs(O)*B<=1)
assert s.check()==z.sat
print("ambiguous gap equality, A and reported A",s.model()[X],s.model()[O])
# Saturation counterexample, low-band enumeration at one shear.
b=F(3,2)
u=F(3,4)
low=[]
for m in range(1,6):
    for j in range(-4,2):
        B=m*u+b*j
        if gcd(m,j)==1 and 1<=B<=2: low.append((B/m,m,j))
assert max(low)==(F(3,8),4,-1)
print("nearest low-band witness",max(low))
assert F(2,6)<F(3,8)
# Unit selection rejects actual positive-measure turns.
k=1-1*(-1)
a=F(3,2)
c=F(6)
assert k==2 and F(1,4)<2*k/(a*c)<F(1,2)
print("nonunit helper A",2*k/(a*c))
for n in (1,4,16,64,256):
    e=A(2)**(-2*n-24)
    density=24*30/(pi*e**2)
    risk=2*10**6*(-A(30)).exp()
    assert risk<A('1e-6')
    show("witness n, density, risk cap", n,density,risk)
