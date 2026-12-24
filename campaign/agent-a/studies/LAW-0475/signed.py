"""Rational verification of all-size supporting pair bounds and short exact segments."""
from fractions import Fraction as F
from math import comb

def pair(n):
    for z in range(n+1):
        idle,active=n-z,2*z*(n-1)
        u,v=F((n-z)*(1-z),4),F(3*z*(z-1),4)
        assert u+v==F(n*(1-z),4)+z*(z-1)
        assert u>=-F(n-2,4)*idle and v<=F(3,8)*active
        if z==1: assert u==v==0
    for s in range(1,n+1):
        for z0 in range(n-s+1):
            total=0
            for l in range(s+1):
                z=z0+l
                moment=F((n-z)*(1-z),4)+F(3*(z-1),4)*(z0*F(1,3)**s-l*F(1,3)**(s-1))
                total+=comb(s,l)*(-1)**l*moment
            assert total==(F(n,4) if s==1 else 0)
    e=F(1,4)
    beta=-F(2*n+1,12*(2*n-1))
    p00=F(n-1,4*(2*n-1))
    assert F(n,4)-n*n*e/4+n*(n-1)*p00+3*n*n*beta/4==0
    x=(F(1,4*n),F(2*n+1,3*n),F(0))
    y=(F(1,2),F(2,3),F(1,4))
    p=F(4*n-1,3*(2*n-1))
    a0=F(n,2*n-1)
    for high in [False,True]:
        if high:
            v=(F(1),F(0),F(1))
            slope=F(3*(4*n-3),16*(n-1))
            da=F(3*n,2*(n-1))
            dc=F(3*(2*n-1),4*(n-1))
        else:
            v=(F(n-1,2*n),F(2,3),F(n-2,4*n))
            slope=-F(3*(n-1),4)
            da=-3*n
            dc=F(3*n*(2*n-1),2)
        for eps in [F(0),(1-a0)/(da+dc),F(1,1000)]:
            a,c=a0+da*eps,dc*eps
            b=1-a-c
            if min(a,b,c)<0:
                assert n>8 and eps==F(1,1000)
                continue
            actual=tuple(a*l+b*r+c*t for l,r,t in zip(x,y,v))
            assert actual==(e,p-eps,p00+slope*eps)
for n in range(2,33):
    pair(n)
print("signed pair identity and ratio bounds N=2..32")
print("lower and upper mixture segments checked at both endpoints N=2..32")
print("epsilon 1/1000 checked for nonnegative weights including N=2..8")
