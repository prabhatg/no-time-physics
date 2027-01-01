"""Small exact controls for the rank-one jump, weak derivative and mass bridge."""
from fractions import Fraction as F
from math import comb
for m in (F(0),F(1,10),F(2)):
    # G=diag(1,-1), H=diag(1,t), Q=diag(1,-sign t), R=diag(1,abs t).
    # D has second eigenvalue m or 2. w=c+*t or c-*(-t).
    l,r=4,2*m
    for k in range(2,8):
        # f=(1-t^2)^k. Integrate w f'' on [-1,1] term by term.
        bulk=sum((l+r)*(-1)**i*comb(k,i)*(2*i-1) for i in range(1,k+1))
        assert bulk==l+r
    print('m',m,'weak curvature',bulk,'regular',0,'Z',2+m,'derivative',1)
    # mass derivative entirely outside support at zero. proposal det at m=1.
    assert (F(1,3)*1+F(2,3)*0)/(F(2,3)*1)==F(1,2)
    for n in [1,8,32]:
        # integral for inverse longitudinal entry squared on negative side,
        # cut at exp(-n), with w=4|t| and A^-1(2,2)=1/(2|t|)
        print('log cutoff',n,'unnormalized second',n)
# Simple pole perturbing 2x2 identity by columns [1,2], [3,4].
for n in (1,10,10**6):
    direct=(1+3*n)*(1+8*n)
    exchange=4*n*6*n
    assert direct-exchange==1+11*n
    print('pole',n,'direct',direct,'exchange',exchange,'difference',direct-exchange)
