"""Independent rational checks. Frequencies in radians. No natural data."""
from fractions import Fraction as F
# Dimensionless Y=(omega/q/s)^2; V=(v/s)^2; W=(w/s)^2;
# Z=(z/s)^2. Both micro-inertias are I. Both springs rho*s^2.
beta=F(1,4)
V=(F(299792458,4000))**2
W=1+beta**2*V/(V-1)
assert V*(1+beta**2)+W<4*V and 3<4*V

def test(eps,z):
    # eps=Iq^2/rho
    d=lambda Y:W-Y-beta**2*V*Y/(V-Y)
    b=lambda Y:1/(1+eps*d(Y))
    h=lambda Y:1/(1+eps*(z-Y))
    f=lambda Y:1-Y+(1-b(Y))+(1-h(Y))
    delta=lambda Y:(1-Y)*(1-Y/V)/Y
    assert d(F(1))==0 and b(F(1))==1
    if z==1:
        assert f(F(1))==0
        lo=hi=F(1)
    else:
        lo,hi=z,F(1)
        assert 1+eps*(z-1)>0
        assert f(lo)>0 and f(hi)<0
        for _ in range(96):
            mid=(lo+hi)/2
            if f(mid)>0:lo=mid
            else:hi=mid
        assert f(lo)>=0 and f(hi)<=0
    # Product relative to conjecture when G unchanged
    print('Iq^2/rho %.8g Z %.7f Y %.14g delta %.12g ratio %.12g'%(eps,z,lo,delta(lo),delta(lo)/(eps*beta**2)))
    if z==F(1): assert delta(lo)==0
    if z==F(31,32):assert 0<delta(hi)<delta(lo)<eps*beta**2
    if z==F(1,2):assert delta(hi)>eps*beta**2

for eps in (F(1,1000),F(1,10**7)):
    for z in (F(1),F(31,32),F(1,2)): test(eps,z)
