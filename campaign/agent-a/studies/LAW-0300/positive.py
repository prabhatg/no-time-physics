"""Exact lower bounds by one positive transfer and a trial-overlap estimate."""
from leakage import data
from fractions import Fraction as F
from math import isqrt
for d in range(1,4):
    a,D,L=data(d)
    for u in (F(1,4),F(1)):
        m=1-u*D
        assert m>u*a
        M=u*a+u*u*L[0]/m
        for k,r in ((1,1),(2,0)):
            w=k*u*a
            v=u*u*L[r]/(m-u*a)**2
            assert 0<v<1
            ratio=v/(w*M)
            T=max(1,isqrt(ratio.numerator//ratio.denominator))
            lo=w*(1-M*T)-v/T
            assert lo>F(9,10)*w and lo<m
            floor=lo*10**19
            print('V u sector T gap strictly above (units 1e-19)',2**d,u,('charged' if k==1 else 'neutral'),T,floor.numerator//floor.denominator)
