"""All rational enclosures. Alternating atan and signed Taylor bounds."""
from fractions import Fraction as F
from functools import lru_cache
def atan(x):
    return sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(24))
p=16*atan(5)-4*atan(239)
pi=F(314159265358979323846,10**20)
assert pi+F(1,10**26)<p<pi+F(1,10**20)-F(1,10**26)
assert 20*F(1,49*5**49)<F(1,10**26)
@lru_cache(None)
def trig(x,sign):
    # cosh or cos(pi*x) within 1e-17 for 0<=x<=1; Lipschitz <= 25.
    assert 0<=x<=1 and sign in (-1,1)
    S=10**27
    y=int(x*pi*S)
    t=v=S
    for j in range(1,20):
        t=t*y*y//(S*S*2*j*(2*j-1))
        v+=t*sign**j
    # first step amplifies prior rounding by at most 5, then all factors <1
    assert t<1000
    return F(v,S)
def face(W,i,L,t):
    c=trig(F(2*i,L),-1)
    r=3*(trig(F(2,W),1)+2)
    for k in [0,1]:
        v=trig(F(2*(t+k),W*10**10),1)
        assert (2*k-1)*((v+2)*(2+c)-r)>F(1,10**14),(W,i,L,t,k)
