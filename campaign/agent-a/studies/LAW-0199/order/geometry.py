"""Separate station, moving-interval and disjoint echo records. Arb 128-bit."""
from flint import arb,ctx
from shared import get
import numpy as np
ctx.prec=128
a=arb
sqrt2=a(2).sqrt()
L=a(6)/25
beta=1/sqrt2
assert (L/(1-beta)+L/(1+beta)-4*L).contains(0)
assert a(74)/100-L>2*L
assert a(74)/100+L<1
D=10**7
def positive(u,v):
    if u>0:return v>=0 or u*u>2*v*v
    return v>0 and 2*v*v>u*u

def member(pt,b,echo):
    # dyadic-independent integer arithmetic in Q[sqrt 2], margins by Arb
    t,x,*tail=map(int,pt)
    t-=D
    length=(24 if echo else 48)*10**5
    offset=(74 if echo else 0)*10**5
    y=x-offset
    s=sum(u*u for u in tail)
    for sign in (-1,1):
        dt=length-sign*t
        phase=sign*b*length//2
        ok=dt>0 and positive(dt**2-s-y*y-2*phase**2,2*phase*y)
        dist=((a(x)/D-a(offset)/D-sign*b*(2*L)*beta)**2+a(s)/D**2).sqrt()
        v=(L if echo else 2*L)-sign*a(t)/D-dist
        assert v>0 if ok else v<0
        if not ok:return 0
    return 1
def geometry(d,n):
    xyz,_=get(d,n,0)
    mask=[set() for j in range(4)]
    for i,pt in enumerate(np.rint(xyz*D).astype('int64')):
        for key,b in enumerate([0,1,-1,0]):
            if member(pt,b,key==3):mask[key].add(i)
    assert not (mask[3]&(mask[0]|mask[1]|mask[2]))
    return mask
