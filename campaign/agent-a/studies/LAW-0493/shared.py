"""Exploratory reference-sharing extension. Stable logarithmic magnitudes."""
from math import *
from itertools import product
from fractions import Fraction as Q
from statistics import NormalDist
B=2588572455.
W=2.207e-25*9.8*3.9e-6*2*pi/6.62607015e-34
phi=W/B
# magnitude of ((1-c+c*z)/(1+(1-c)*(1-z)))**N. z=exp(i*theta).
def cell(c,theta,N):
    d=4*sin(theta/2)**2
    if 1-c*(1-c)*d<=0: return 0.
    return exp(.5*N*(log1p(-c*(1-c)*d)-log1p((1-c)*(2-c)*d)))
def envelope(c,t):
    n=2*round(t*B)
    return cos(phi/4)**2*cell(c,phi/2,n)+sin(phi/4)**2*cell(c,pi+phi/2,n)
for t,target in [(20.0207,.0049689),(20.0207,.016802),(8.4-NormalDist().inv_cdf(.9875)*.4,.5/e),(8.4,.5/e)]:
    low,high=0.,1.
    for _ in range(60):
        mid=(low+high)/2
        if envelope(mid,t)>=target: high=mid
        else: low=mid
    print('t %.8f target %.8g necessary c %.9f leading %.9f'%(t,target,high,1+log(target)/(W**2/(2*B)*t)))
for c in (0,.5,.8,.9,.95,1):
    print('c %.2f 20s cap %.9g 5s cap %.9g'%(c,envelope(c,20.0207),envelope(c,5.0407)))
# Blind thinning of a fully shared reference until s*N successful ticks.
t=20.0207
N=2*round(t*B)
for s in (1,.99,.95,.9,.5):
    def gain(theta):
        return exp(-.5*round(N*s)*log1p(4*(1-s)*sin(theta/2)**2/s**2))
    up=cos(phi/4)**2*gain(phi/2)+sin(phi/4)**2*gain(pi+phi/2)
    print('s %.3f thinning cap %.9g'%(s,up))
# Exact two independent geometric races at contacts for small exposure vs direct recursion.
import cmath
def direct(n,c,z):
    # Number of private contacts X before a reference success has P(X=x)=q^x(1-q).
    q=(1-c)/(2-c)
    state={0:1}
    for i in range(n):
        nxt={}
        for k,v in state.items():
            for j in range(55):
                for u,y in ((1,c),(0,1-c)):
                    nxt[k+j+u]=nxt.get(k+j+u,0)+v*q**j*(1-q)*y
        state=nxt
    return sum(v*z**k for k,v in state.items())
for n,c,a in product((1,2,3,5),(.0,.3,.8,1.),(.1,.7,2.1,3.)):
    z=cmath.exp(1j*a)
    assert abs(direct(n,c,z)-((1-c+c*z)/(1+(1-c)*(1-z)))**n)<1e-11
    assert abs(abs(direct(n,c,z))-cell(c,a,n))<1e-11
print('64 direct stop checks passed')
