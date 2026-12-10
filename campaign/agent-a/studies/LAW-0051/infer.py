"""Only observations are accepted. Y and scenario labels are held out."""
from fractions import Fraction as F

def infer(q,x,h,inlet,outlet,k0,k1,b,j):
    local=q-12*x-15*h-(k1-k0)
    net=local+inlet-outlet
    old=F(local,20)
    gross=F(net-b,20) if b is not None else None
    if b is None or j is None:
        return old,gross,None,None,None
    assert b>=j>=0 and j%20==0 and (b-j)%4==0
    active=F(net-j,20)
    warm=(b-j)//4
    split=active-2*warm
    return old,gross,split,split-3,active+3
