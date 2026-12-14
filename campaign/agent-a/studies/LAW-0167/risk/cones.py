"""Independent fixed-background continuum screen with an anchored density."""
from pathlib import Path
from math import isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from boxes import Q,Box,pi,root
def sqrt(x):return Box(root(x.lo,2).lo,root(x.hi,2).hi)
def clip(x):
    S=10**16
    return Box(Q(x.lo*S//1,S),Q(-(-x.hi*S//1),S))
def volume(z,n):
    # a_i=i*m/d, step m/d. g falls monotonically.
    b=1/(1+Q(z))
    m,d=b.numerator,b.denominator*n
    S=10**16
    r=0
    lower=upper=0
    def weight(i):
        t=i*m
        return isqrt((S*S*100000*d**4)//(9*d**4+30000*t*d**3+69991*t**4))
    right=weight_end=weight(n)
    for i in range(n-1,-1,-1):
        left=weight(i)
        w=(i+1)**5-i**5
        lower+=w*right*r**3
        r+=right
        # upper sum to left end via telescoping
        upper+=w*(left+1)*(r+left-weight_end+n-i)**3
        right=left
    scale=Q(m,d)**8/(5*S**4)
    return clip((4*pi/3)*Box(lower*scale,upper*scale))
def atan(x):
    assert 0<x.lo<=x.hi<1
    def value(t):
        if t>Q(1,2):return pi/4-value((1-t)/(1+t))
        a=sum((-1)**k*t**(2*k+1)/(2*k+1) for k in range(24))
        return Box(a,a+t**49/49)
    return clip(Box(value(x.lo).lo,value(x.hi).hi))
def cdf_and_peak(u,r):
    # Integral to u of exp(-y²/2) [1/2-int_0^(r*y) exp(-t²/2) dt / sqrt(2pi)]
    # integrate lower and upper Taylor polynomials on nonnegative intervals.
    assert u.lo>0 and r.lo>0 and u.hi<2 and r.hi<1
    def integrate(z,t,n):
        a=Box(1)
        co=[]
        for k in range(n+1):
            co.append(a)
            a=clip(-a*z*z/(2*(k+1)))
        left=sum((e/(2*i+1) for i,e in enumerate(co)),Box(0))
        c=clip(1/sqrt(2*pi))
        inner=Box(0)
        rt=Box(t)
        for j,e in enumerate(co):
            v=sum((f/(2*i+2*j+2) for i,f in enumerate(co)),Box(0))
            inner+=v*e*rt/(2*j+1)
            rt=clip(rt*t*t)
        return clip(2*z*c*left),clip(z*z*c*c*inner)
    # odd Taylor degree 15 is positive on y<=2 by remainder <=2^16/16!
    a,b=integrate(u.lo,r.lo,15)
    c,d=integrate(u.hi,r.hi,16)
    return Box(a.lo,c.hi),Box(a.lo/4-d.hi,c.hi/4-b.lo)
def test(n):
    print('cells',n)
    a,b,c=[volume(z,n) for z in ['0','.510','.934']]
    print('volume',a.show(),b.show(),c.show())
    x=1/b-1/a
    y=1/c-1/b
    r=clip(sqrt(x/y))
    print('r',r.show())
    for A in [Box(1),Box('.5'),clip(8*pi/100),clip(16*pi/100)]:
        u=clip(Q('2.09973')/A/sqrt(x+y))
        survival,p=cdf_and_peak(u,r)
        event=p+atan(r)/(2*pi)
        print('A',A.show(6),'positive peak',event.show(9),'continuous survival',survival.show(9))
        assert event.hi<Q(1,4)
        if n>=65536:assert max(event.hi-event.lo,survival.hi-survival.lo)<Q('.002')
for n in [8192,65536]:test(n)
