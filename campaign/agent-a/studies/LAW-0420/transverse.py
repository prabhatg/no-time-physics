"""Independent transverse scalar test. All quantities dimensionless, s=r.
Exact inequalities in transverse.md. Quadratures and examples are checks.
"""
from math import pi,sqrt,exp,sin,log,fsum
import numpy as np
from scipy.integrate import quad
from scipy.special import k0,k1

def f(x): return (1+x)*exp(-x)
def d(x): return f(x)-f(sqrt(2)*x)/sqrt(8)
def area(z):
    # k - sin(k) without cancellation near 0
    if z<.02:return z**3*(1/6-z**2*(1/120-z**2*(1/5040-z**2/362880)))
    return z-sin(z)
def nd(z,x): return area(sqrt(max(0.,(z-x)*(z+x))))
def tail(L,H):
    lo=2*L**3/(9*pi*f(L/2))
    hi=4*sqrt(2/pi)*sqrt(H)*exp(-H/2)*(1+1/H)*(1+5/(2*H)+35/(16*H**2))
    return lo,hi

def out(*a):
    print(' '.join('%.10g'%x if not isinstance(x,str) else x for x in a))
def q(g,a,b):
    return quad(g,a,b,epsabs=1e-14,epsrel=2e-11,limit=400)[0]

out("x=mr Y via K1 F via K0 D via K0 D calculated directly")
for x in [0,.1,1,3,10,20]:
    vals=[2/pi*q(lambda z: g(z)*sqrt((z-x)*(z+x)),x,np.inf)
          for g in (k1,lambda z:z*k0(z))]
    v=2/pi*q(lambda z:z*k0(z)*nd(z,x),x,np.inf)
    for a,b in zip(vals+[v],[exp(-x),f(x),d(x)]):
        assert abs(a-b)<2e-11
    out(x,*vals,v,d(x))
out("L H low/U high/U total/U")
for L,H in [(.5,10),(.1,20),(.05,30),(.1,40)]:
    a,b=tail(L,H)
    out(L,H,a,b,a+b)
L=.1;H=20
assert sum(tail(L,H))<.000841
# Adversary: two measures calibrated to F(r/2)=1 with identical band.
# 1/4 of short-range force from x=1, remainder from x=20 vs 60.
for x in [20,60]:
    w=[.25/f(.5),.75/f(x/2)]
    assert all(nd(z,x)==0 for z in np.linspace(L,H,500))
    F,D=[fsum(a*b(t) for a,t in zip(w,[1,x])) for b in (f,d)]
    assert abs(sum(a*f(t/2) for a,t in zip(w,[1,x]))-1)<1e-14
    out("hidden x, F, D",x,F,D)

# Stress mixture. Vary endpoint sampling and check monotone interval enclosure.
poles=[(x,.25/f(x/2)) for x in (0,1,4,20)]
D=fsum(w*d(x) for x,w in poles)
B=fsum(2/pi*w*q(lambda z:z*k0(z)*nd(z,x),max(x,L),H) for x,w in poles)
out('D, retained D, missing',D,B,D-B)
assert 0<=D-B<=sum(tail(L,H))
for n in [32,128,512,2048,8192]:
    edges=np.geomspace(L,H,n+1)
    values=np.array([fsum(w*nd(z,x) for x,w in poles) for z in edges])
    mass=-2/pi*np.diff(edges*k1(edges))
    assert np.min(mass)>0 and np.min(np.diff(values))>=-1e-12
    lower=mass@values[:-1]
    upper=mass@values[1:]
    assert lower<=B<=upper
    out('cells, lower, upper incl tails',n,lower,upper+sum(tail(L,H)))

# Telescoping check by direct force sum and exact positive remainder.
for J in (1,10,100,10000):
    part=fsum((f(x*sqrt(j))/j**1.5-f(x*sqrt(j+1))/(j+1)**1.5)*w
              for x,w in poles for j in range(1,J+1))
    F=fsum(f(x)*w for x,w in poles)
    rem=fsum(f(x*sqrt(J+1))*w for x,w in poles)/(J+1)**1.5
    assert abs(F-part-rem)<1e-12 and rem<=F/(J+1)**1.5+1e-14
    out('terms, reconstructed, residual, fractional ceiling',J,part,rem,(J+1)**-1.5)
