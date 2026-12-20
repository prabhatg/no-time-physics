"""Infinite Poisson stress in 3D. All bracket signs use Arb intervals."""
from flint import arb as A, ctx
from math import comb
from functools import lru_cache
from collections import defaultdict

ctx.prec=192
pi=A.pi()
def gate(k):
    return A(1) if k<4 else A(4)/(k+1)
def poisson():
    weights=[A(-8).exp()]
    for k in range(1,181):
        weights.append(weights[-1]*8/k)
    # sum through 179, then a geometric upper bound
    tail=weights.pop()*2
    W=A(0,tail)
    def avg(f):
        return sum(w*f(k) for k,w in enumerate(weights))
    mean=avg(gate)+W
    v=avg(lambda k: gate(k)**2)+W-mean**2
    b=[]
    scale=A(1)
    for i in range(1,26):
        d=avg(lambda k: sum((-1)**(i-r)*comb(i,r)*gate(k+r) for r in range(i+1)))+W*2**i
        scale=scale*8/i
        b.append(scale*d*d)
    return v,b
V,b=poisson()
a,h=b[:2]
tail=V-a-h
amp=(12*h/a*(3/(2*pi))**A('1.5'))**(A(2)/5)
other=(4*h/a/(2*pi).sqrt())**(A(2)/3)
print("variance b1 b2 rem Bc amp_refresh amp_fixed")
print(*(f'{float(x):.13f}' for x in (V,a,h,tail,V-a,amp,other)))

# Number of equal-colour allocations of 3-axis labels on two sets of n.
s=[1,3]
simple=[A(1),A(1)/6]
@lru_cache(None)
def refresh(t):
    # Condition on 2j active steps. Odd lengths cannot return.
    while len(s)<=t//2:
        j=len(s)
        y,err=divmod((10*j*j-10*j+3)*s[-1]-9*(j-1)**2*s[-2],j*j)
        assert not err
        s.append(y)
        simple.append(simple[-1]*(2*j-1)/(18*j)*s[-1]/s[-2])
    p=A(2)**(-t)
    r=p
    for k in range(2,t+1,2):
        p=p*((t-k+2)*(t-k+1))/(k*(k-1))
        r+=p*simple[k//2]
    return r
@lru_cache(None)
def line(t):
    return ((A(2*t+1)).lgamma()-2*A(t+1).lgamma()-t*A(4).log()).exp()

def brute():
    P={(0,0,0):1}
    for t in range(1,11):
        D=defaultdict(int)
        for x,count in P.items():
            D[x]+=6*count
            for i in range(3):
                for sign in (-1,1):
                    y=list(x)
                    y[i]+=sign
                    D[tuple(y)]+=count
        P=D
        assert abs(A(P[0,0,0])/12**t-refresh(t))<A('1e-12')
        if t==3:
            L=64
            m=A(0)
            for x,n in P.items():
                w=A(n)/12**t
                m+=(2*pi*sum(x)/(L*A(3).sqrt())).cos()*sum(c*w**(j+1) for j,c in enumerate(b))
            m=m-a+A(0,V*refresh(t)**25)
            lo,hi,app=bounds(L,t,False)
            assert lo<m and m<hi
            print("t=3 L64 lo direct hi pair_approx",*(f'{float(x):.11g}' for x in (lo,m,hi,app)))
    print("Cubic returns agree through t=10")
@lru_cache(None)
def bounds(L,t,fixed):
    q=2*pi/L
    z=(q/(2*A(3).sqrt())).cos()
    lost=a*(1-z**(2*t))
    if fixed:
        peak=line(t)
        square=(line(2*t)+2*peak**2)/3
    else:
        peak=refresh(t)
        square=refresh(2*t)
    app=h*square-lost
    return app-h*q*q*t*peak/12,app+tail*peak*square,app
def hit(L,fixed,index):
    def positive(t):
        x=bounds(L,t,fixed)[index]
        assert x>0 or x<0
        return x>0
    l=0
    r=1
    assert positive(l)
    while positive(r):
        l,r=r,2*r
    while r-l>1:
        m=(l+r)//2
        if positive(m):l=m
        else:r=m
    assert positive(r-1) and not positive(r)
    return r
def scan(fixed):
    print("fixed" if fixed else "refreshed","L earliest latest pair q^exp*t endpoints")
    rows=[]
    for j in range(6,18):
        L=2**j
        r,u,p=[hit(L,fixed,k) for k in range(3)]
        assert r<=p<=u
        scale=(2*pi/L)**(A(4)/(3 if fixed else 5))
        if j>=15 and not fixed:
            assert abs(scale*r/amp-1)<A('.01') and abs(scale*u/amp-1)<A('.01')
        print(L,r,u,p,*(f'{float(x*scale):.7f}' for x in (r,u)))
        rows.append((r,u))
    out=[]
    for k in (0,1):
        fit=sum(i*A(row[k if i>0 else 1-k]).log() for i,row in zip(range(-2,3),rows[-5:]))/(10*A(2).log())
        out.append(fit)
        assert abs(fit-A(4)/(3 if fixed else 5))<A('.04' if fixed else '.02')
    print("last five slope endpoints rounded",*(f'{float(x):.8f}' for x in out))
    return out
brute()
assert scan(False)[1]<scan(True)[0]
# Exploratory independent stiffness tolerance. Keep both adjacent signs.
for L,t in ((64,6),(131072,2248)):
    margin=min(bounds(L,t-1,False)[0],-bounds(L,t,False)[1])
    assert margin>0
    print('posthoc margin and fraction Bc',L,f'{float(margin):.8g}',f'{float(margin/(V-a)):.8g}')
