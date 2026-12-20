"""Independent spin audit. Exact local coefficients and a round four-sphere test."""
from fractions import Fraction as Q
from math import factorial, fsum, exp

def rs(mu):
    # mu = m^2/R in the convention R < 0 for anti-de Sitter
    return 4*(1+12*mu)-3*(1+48*mu)

print('gravitino formal, AdS Einstein reduction',rs(Q(0)), rs(-Q(1,12)))
assert (rs(0),rs(-Q(1,12)))==(1,9)

def moments(k):
    return 3*factorial(k+1)-factorial(k+2)

mf,mv=Q(7,8),Q(1)
assert (moments(0),moments(1))==(1,0)
print('profile moments',moments(0),moments(1))
spectral=48*mf-4*12*mv
fixed=48*mf-3*12*mv
assert (spectral,fixed)==(-6,6)
print('signed Einstein shift spectral, fixed',spectral,fixed)
# Exact determinant ratios for one positive longitudinal eigenvalue e.
# Squared orbit integrals remove square roots. Faddeev-Popov factor
# e*sqrt(Y) over the Gaussian sqrt(e*Y). X is a physical form factor.
for e in (Q(1,2),Q(1),Q(3)):
    for X in (Q(2,3),Q(1),Q(4,3)):
        for Y in (Q(1,4),Q(1),X):
            fp_sq=e*e*Y
            integral_sq=fp_sq/(e*Y)
            full_sq=(e*X)**2/(e*X)
            assert integral_sq==e and full_sq/integral_sq==X
print('longitudinal tests',27)

def test(r):
    def g(n):
        z=n/(r*r)
        return (3-z)*z*exp(-z)
    # Round S4 with radius r in units L, n=0 scalar zero mode omitted.
    nrange=range(1,12*r+1)
    s=fsum((n+1)*(n+2)*(2*n+3)//6*g(n*(n+3)) for n in nrange)
    v=fsum(n*(n+3)*(2*n+3)//2*g((n+1)*(n+2)) for n in nrange)
    w=-fsum(2*(n+1)*(n+2)*(n+3)//3*g((n+2)**2) for n in range(12*r+1))
    t=3/(r*r)
    return (t*s,t*v,t*w,t*(42*w+12*(v-s)),t*(42*w+12*v))
print('r/L scalar coexact signed_Weyl spectral fixed')
for r in (2,4,8,16,32,64):
    row=test(r)
    print(r, *('%.7f'%v for v in row))
assert max(abs(x-y) for x,y in zip(row,[1,-3,1,-6,6]))<2e-5
