"""Independent real-space causal convolution by exact scaled power series."""
from flint import ctx, arb, fmpz, fmpz_series
from fractions import Fraction as Q
from functools import lru_cache

N=1700
ctx.prec=1024
ctx.cap=N
def ball(q):
    return arb(q.numerator)/q.denominator

@lru_cache(None)
def coefficients(a):
    p,q=a.numerator,a.denominator
    v=fmpz(2)
    h=[]
    for n in range(N):
        h.append(v)
        v*=-q*(n+3)
    x=fmpz_series([0,1])
    H=fmpz_series(h)
    V=H/(1-p*x*H)
    assert V.prec==N
    assert V[0]==2 and V[1]==4*p-6*q
    assert all(0<(-1)**n*V[n]<=abs(h[n]) for n in range(N))
    return V

def kernel(a,x):
    X=ball(x)
    assert 0<=X<=256
    V=coefficients(a)
    z=X/a.denominator
    b=arb(0)
    for n in range(N-1,0,-1):
        b=(V[n]+b)*z/(n*n)
    value=ball(a)**2*(V[0]+b)
    ratio=(2*X)*(N+3)/(N+1)**2
    assert ratio<1
    tail=(2*X)**N*(N+1)*(N+2)/arb.fac_ui(N)/(1-ratio)
    return value+arb(0,tail.upper())

def finite(z):
    assert z.rad()<arb('1e-15') and z.is_finite()
    return z.str(19 if abs(z)<100 else 80)

def target(M,A):
    return (2*ball(M*A).sqrt()).bessel_j(0) if M*A else arb(1)

for r in [4,16,64,256]:
    for M in [0,1]:
        a=Q(r,r+M)
        for A in [Q(0),Q(1,256),Q(1,16),Q(1)]:
            w=kernel(a,r*A)
            v=target(M,A)
            print('fixed r M A mean target difference',r,M,A,finite(w),finite(v),finite(w-v))
            if A==0:assert w.overlaps(ball(2*a*a))
        gaps=[]
        for x in [Q(0),Q(1,4),Q(1),Q(4),Q(16)]:
            if x>r:continue
            w=kernel(a,x)
            v=target(M,x/r)
            profile=kernel(Q(1),x)
            print('layer r M x mean profile target difference',r,M,x,finite(w),finite(profile),finite(v),finite(w-v))
            if x:gaps.append(abs(w-v))
        if r==256:assert any(t>arb('0.05') for t in gaps)
        for S in [Q(1,4),Q(1),Q(4),Q(16),Q(1,10**12),Q(1,10**48)]:
            s=ball(S)
            z=s/r
            h=1-z*z.exp()*z.expint(1)
            T=1/(M+s*h)
            assert h>0 and h<1
            print('Laplace r M s full s*full absolute_error',r,M,S,
                  finite(T),finite(s*T),finite(T-1/(s+M)))

# Exploratory asymptotic diagnostics after the real-space comparison.
z=arb(1)/16
remainder=(z*z+4*z+2)*z.exp()-2
assert remainder<arb(1)/2
print('profile remainder upper x<=1/32',finite(remainder))
f=g=h=arb(0)
fac=1
for n in range(50):
    if n:
        h+=arb(1)/n
        fac*=n
    c=arb((-1)**(n+1)*(n+2))/(fac*fac)
    f+=c
    g+=h*c
# First omitted term at n=50, H_n <= n, successive ratios <1/2.
tail=arb(2*52*50)/(fac*50)**2
f+=arb(0,tail.upper())
g+=arb(0,tail.upper())
const=f*arb.const_euler()-2*g
print('M=A=1 log_coefficient constant_coefficient',finite(f),finite(const))
assert f>0 and const<0
for r in (4,16,64,256):
    asym=(f*arb(r).log()+const)/r
    d=kernel(Q(1),Q(r))-1
    actual=kernel(Q(r,r+1),Q(r))-target(1,Q(1))
    assert actual<0
    print('r massless_scaled massive_actual massive_first_order',r,
          finite(r*r*d),finite(actual),finite(asym))
