"""Periodic relativistic c bubble, no ultraviolet cutoff. Tail bounded uniformly."""
from flint import arb,ctx
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
ctx.prec=100
K=4096
T=arb(8).sqrt()

def guess(step,m):
    # provisional centers only
    q=np.arange(K+1)*float(step)
    def terms(p):
        a=np.sqrt(1+(q+p)**2)
        b=np.sqrt(1+(q-p)**2)
        s=a+b
        t=s/(2*a*b)
        t[1:]*=2
        return lambda e: np.sum(t/(s*s-e*e))
    goal=terms(0)(m/100)
    g=terms(1)
    return brentq(lambda e: g(e)-goal, 0,2.82842)

@lru_cache(None)
def terms(step,p):
    d=arb(step.numerator)/step.denominator
    assert K*d>=2
    out=[]
    for j in range(K+1):
        q=d*j
        a=(1+(q+p)**2).sqrt()
        b=(1+(q-p)**2).sqrt()
        s=a+b
        out.append(((1 if j else arb(1)/2)*s/(a*b),s*s))
    tail=2/(3*d**3*K**2)
    def bubble(e):
        assert 0<e<T
        z=e*e
        v=sum(x/(y-z) for x,y in out)
        # 2 * sum_{j>K} 2/(3 j^3 d^3) <= tail
        return v+arb(tail/2,tail/2)
    return bubble

def bracket(step,m):
    e=arb(m)/100
    root=round(guess(step,m)*10**8)
    g=terms(step,1)
    goal=terms(step,0)(e)
    for i in range(15):
        err=2**i
        lo=arb(root-err)/10**8
        hi=arb(root+err)/10**8
        if g(lo)<goal<g(hi):break
    else: raise RuntimeError
    D=T-(e*e+4).sqrt()
    a,b=(T-hi)/D,(T-lo)/D
    p=int((a*10**5).floor().unique_fmpz())
    q=int((b*10**5).ceil().unique_fmpz())
    passed=99000<p<=q<101000
    assert passed or q<99000 or p>101000
    return m,root-err,root+err,p,q,int(passed)

print('W,L,rest100,lower1e8,upper1e8,scoreLo1e5,scoreHi1e5,gapPass')
for W in (8,16):
    for L in (16,32,48,64):
        for m in (100,150,180,195):
            print(W,L,*bracket(F(W,L),m),sep=',')
