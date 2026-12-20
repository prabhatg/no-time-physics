"""Analytic bounds for two-rail propagation, with no primary samples."""
from fractions import Fraction as Q
from math import sqrt, exp
n=32
legs=2*n
d=Q(1,legs)
D=10**12
r=10**7
z=Q(2*legs,r)
# E_i unit exponential. Chernoff at 1/2 for sum E_i exceeding twice its mean.
# Rational lower bound e > 2.718, so this upper bound uses no transcendental input.
tail=(2/Q(2718,1000))**legs
assert tail<Q(3,10**9)
def bound(p):
    total=0
    prod=1
    for i in range(legs):
        a=1+(i+1)*d
        b=a+z
        ratio=(a/(a-d))**p
        prod*=ratio/(ratio+1)
        rate=r*a**p
        total+=D*b**(4*p)*(8*d*d/rate**2+24*d/rate**3+24/rate**4)
    assert prod**2<=Q(2**p,4**legs)
    assert total+tail<Q(1,100)
    return prod,total
def pair(p):
    # Sum E_0 + E_1 if both legs meet the first-bounce timing budget.
    k=float((2*d/100)*10000*(1+2*d*Q(101,100))**p)
    return 1-exp(-k)*(1+k)
print('total tail upper %.12g'%tail)
print('p strict_upper telescoped_upper marked_flood_failure_upper sparse_first_bounce_success_upper')
for p in range(3):
    prod,loss=bound(p)
    print(p,*('%.12g'%v for v in (prod,sqrt(2**p)/2**legs,loss+tail,pair(p))))
