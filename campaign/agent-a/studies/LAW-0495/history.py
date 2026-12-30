"""Exact per-leg updates, null exchanges and accelerated radar. c=m=1."""
from math import exp,expm1,cosh,sinh,sqrt,cos,pi,fsum
from itertools import product
def md(a,b):return a[0]*b[0]-a[1]*b[1]
def tangent(y):return cosh(y),sinh(y)
def add(a,b,k=1):return tuple(x+k*y for x,y in zip(a,b))
def advance(Y,U,L,T):
    f=-expm1(-L/T)
    D=md(Y,U)-1
    # ∫ R ds = L + T D f.  ∫ Y² ds uses two exponential moments.
    diff=add(Y,U,-1)
    action=L+2*D*T*f+md(diff,diff)*T*f*(1-f/2)
    out=add(Y,diff,-f)
    clock=L+T*D*f
    assert abs(clock-action-T*(md(out,out)-md(Y,Y))/2)<3e-12
    return out,clock,D*f,action
def run(path,t,steps=1,reverse=1):
    Y=tangent(reverse*path[0][0])
    cost=proper=clock=action=0.
    X=(0.,0.)
    Z=add(X,Y,-t)
    for rapidity,L in path:
        U=tangent(reverse*rapidity)
        for j in range(steps):
            l=L/steps
            nxt,a,h,g=advance(Y,U,l,t)
            # moving material, local branch labels and the delayed center
            X=add(X,U,l)
            Z=add(add(Z,U,l),add(nxt,Y,-1),-t)
            assert max(map(abs,add(add(X,nxt,-t),Z,-1)))<1e-9
            cost+=h
            clock+=a
            action+=g
            proper+=l
            Y=nxt
    assert abs(clock-proper-t*cost)<1e-9
    return clock-proper,cost,action-proper,md(Y,Y)
path=[(.2,.3),(.7,.9),(-.7,.2),(.45,1.5)]
ref=run(path,.3)
print('same record under sign and subdivision: extra clock, H, excess action, final squared mass')
for n in (1,8,256):
    for s in (-1,1):
        r=run(path,.3,n,s)
        print(n,s,*['%.9g'%x for x in r])
        assert max(abs(x-y) for x,y in zip(r,ref))<1e-10
assert abs(run([(.6,5)],.2)[0])<1e-12
print('coast null, reversed history cost %.10g'%run(path[::-1],.3)[1])
# Equal endpoints and total geometric duration, different contact order.
for route in [[.6,.6,-.6,-.6],[.6,-.6,.6,-.6]]:
    p=[(0,0)]+[(x,.2) for x in route]+[(0,20)]
    print('ordering',route,'extra clock %.10g H %.10g'%run(p,.5)[:2])
# Two radar rays, reception by moving observer. Change arbitrary coordinate boost.
# A starts at origin. B at rest a distance d in A frame. In boosted chart
# reflection has future plus-null coordinate 2d exp(eta), return minus 2d exp(-eta).
for eta,d in product((-2,-.2,0,.3,1.8),(.25,2,11)):
    a,b=2*d*exp(eta),2*d*exp(-eta)
    assert abs(sqrt(a*b)/2-d)<1e-12
print('15 boost and coasting radar checks')
# A observes from circular orbit, reflector at center, relay broadcasts.
# A's proper interval at given beta, label radius r.
for beta in (.1,.6,.95):
    g=1/sqrt(1-beta**2)
    r=3
    for T in (.1,.5):
        z=g*beta*T/r
        C=1/(1+z*z)
        R=1+(g*g-1)*(1-C)
        radar=r*R/g
        assert abs(g*radar/r-1-(g*g-1)*(1-C))<1e-12
        print('orbit beta %.2g T %.2g radial ratio %.9g radar %.10g conventional %.10g'%(beta,T,C,radar,r/g))
# Discrete carried accumulator with arbitrary itinerary, compare restarting each site.
from fractions import Fraction as F
def counts(seed,r,L):
    return [(seed+i*r)//1 for i in range(L+1)]
for n in [1,5,10,20]:
    r=F(3,10); L=7
    v=[counts(F(i,10),r,L*n)[-1] for i in range(10)]
    var=lambda v:sum((i-sum(map(F,v))/len(v))**2 for i in v)/len(v)
    assert all(abs(x-r*L*n)<1 for x in v)
    print('visited',n,'carried count variance',var(v),'fresh per-site seeds',n*var([counts(F(i,10),r,L)[-1] for i in range(10)]))
