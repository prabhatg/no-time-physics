"""Exploratory cross-checks beyond the registered equal pair."""
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(445)
def solve(w,a,x):
    def F(u):
        r=np.sqrt(u+2*x*a)
        return w@(1/r)-(w@r)**3
    u=brentq(F,-2*x*min(a)+1e-14,2,xtol=1e-15)
    r=np.sqrt(u+2*x*a)
    t=w@r
    rho=w/(r*t**3)
    m=rho@a
    h=-(rho@(a/r**2)+3*t*t*m)/(rho@(1/r**2)+3*t*t)
    derivative=-rho@(((a+h)/r)**2)-3*t*t*(m+h)**2
    S=w@(a*r)/t
    assert abs(S-m-2*x*t*t*(rho@((a-m)**2)))<1e-11
    return m,derivative
for n in range(2,10):
    for _ in range(32):
        w=rng.uniform(.2,1,n)
        w/=w.sum()
        a=rng.uniform(.1,2,n)
        a/=w@a
        x=rng.uniform(.001,.1)
        m,d=solve(w,a,x)
        step=1e-5
        fd=(solve(w,a,x+step)[0]-solve(w,a,x-step)[0])/(2*step)
        assert abs(d-fd)<1e-7 and d<0 and 0<m+2*x*d<m
print("256 unequal weight cases satisfy both identities, slope error below 1e-7")
from fractions import Fraction as Q
# An arbitrary common gravity and two transitions in a constant scalar gradient.
common,grad=Q(981,100),Q(1,100)
def gap(me,mg,qe,qg):
    r=Q(me-mg,me)
    ag,ae=[-common-grad*q for q in (qg,qe)]
    response=ag+(ae-ag)/r
    return response,(me*qe-mg*qg)/(me-mg)
p,q=gap(50000000000,49999999999,Q(1,10)+Q(1,10**12),Q(1,10))
s,t=gap(90000000000,89999999998,Q(1,11),Q(1,11))
assert p-s==-grad*(q-t)!=0
print("clock and fall closure exact")
