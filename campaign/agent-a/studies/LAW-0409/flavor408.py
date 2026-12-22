"""Independent common-scale diagnostic. Exact rational upper bounds, no RGE.
Table 2, arXiv:2510.01312, column 10^16 GeV, PDG 2024 inputs.
Run python3 flavor408.py. The five-error box is a sensitivity check only.
"""
from fractions import Fraction as F
from math import isqrt

def ceiling(x):
    # Certified upper bound on sqrt(x), upward rounded at 10^(-15)
    n=10**15
    u=F(1+isqrt(x.numerator*n*n//x.denominator),n)
    assert u*u>=x
    return u

def bounds(n,L):
    s=F(129+2*n,10**6)
    c=F(145+3*n,10**5)
    b=F(606+6*n,10**5)
    t=F(4454-48*n,10**4)
    theta23=F(4743+47*n,10**5)
    theta13=F(419+9*n,10**5)
    mu=F(56745-192*n,10**8)
    tau_hi=F(9639+33*n,10**6)
    tau_lo=F(9639-33*n,10**6)
    assert t>L*b
    q=ceiling(theta23**2+theta13**2)
    K=(tau_hi+b)/(t-L*b)
    projection=(1+K*L)*ceiling(s*s+q*q*b*b)+K*c
    A=(1+K*L)*(s+b*q*q)+K*c
    B=(1+K*L)*q*(s+b)
    assert A+B<tau_lo
    schur=A+B*B/(tau_lo-B)
    return mu,K,projection,schur

for n in (0,5):
    mu,K,P,Z=bounds(n,1)
    print("box",n,"mu_min K projection_ceiling Schur_ceiling")
    print(*(f"{float(a):.11f}" for a in (mu,K,P,Z)))
    assert Z<P<mu
    # Bound is monotone in L until t <= L b or A+B >= tau_lo.
    L=1
    while bounds(n,L+1)[3]<mu:
        L+=1
    print("excluded up/down 10-VEV magnitude ratio through",L)
