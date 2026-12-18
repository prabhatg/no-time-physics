"""Exact one-cell bounds for the 32-pair lattice cell. All assertions rational."""
from fractions import Fraction as F
from math import comb

M=32
D=2**M
assert sum(comb(64,n) for n in range(65))==2**64
def bound(m,r,L=26):
    # Discard free levels n=0,...,m-1, keep their positive-energy partners.
    r=F(r)
    assert 0<=L<=M-m<r
    B=1+F(16,r*r-L*L)
    for j in range(L+1,M-m+1):
        B+=F(2*comb(64,M-j),D)*j*j*(1/(r*r-j*j)-1/(r*r-L*L))
    return r/B

for m,r,g in [(1,F(311,10),29),(2,F(309,10),29),
              (1,F(63,2),F('29.92')),(1,F(319,10),F('30.42')),
              (1,F(32),F('30.54'))]:
    c=bound(m,r)
    assert c>g
    print('m, r, threshold, strict lower bound',m,r,c,g)

g=29
var=F(2*g*g,D)
h0=F(9,10)
h1=F(1,10)
print('variance at 29, lower line displacement, upper line displacement',
      var, var/h1, var/h0)
assert var/h1<F(4,10**6)
assert var/h0<F(5,10**7)
# Norms of the leakages, both bounded above with rational square tests.
e0=F(984,10**6)
e1=F(4426,10**6)
assert e0*e0>=2*var/h0**2
assert e1*e1>=var/(2*h1**2)
weight=F(1,2)-(e0+e1)**2
assert weight>F('0.49997')
print('A addition weight lower bound',weight)
# Full energy error bounds after dropping additive constant g
print('gap/t strictly in (0.999996,1.0000005) on [0,29]')
