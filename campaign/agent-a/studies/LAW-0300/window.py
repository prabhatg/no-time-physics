"""LAW-0300 chemical depth for a vacuum X resonance. GeV and natural units."""
from math import pi,sqrt,tanh
from functools import lru_cache
from flint import arb as A,ctx
import numpy as np
from scipy.special import k1,roots_legendre
from scipy.optimize import brentq
from scipy.integrate import quad
ctx.prec=160
P=1.2209e19
pl=A('1.2209e19')
C=2*25*169*P/(256*pi**3*1.66*sqrt(112))
print('Arb critical string v for assumed Gmu')
for t in ('1e-17','1e-16','1e-10'):
    print(t,(pl*(A(t)/A.pi()).sqrt()).str(9))
print('Arb DeltaNeff',(3*(A('10.75')/A('106.75'))**(A(4)/3)).str(9))
def tc(v): return (v**4/C)**(1/3)

@lru_cache(None)
def grid(n): return roots_legendre(n)

def kernel(x,g,n=28):
    # z=sqrt(s)/T. Resolve pole using panels at geometric multiples of width.
    d=g*g*244/(24*pi)
    h=x*d*2.**np.arange(-2,21)
    knots=np.unique(np.clip(np.r_[0.,1.,3.,7.,13.,24.,45.,85.,x,x-h,x+h],0.,85.))
    a,w=grid(n)
    r=np.diff(knots)[:,None]/2
    z=knots[:-1,None]+r*(1+a)
    q=(z/x)**2
    return np.sum(r*w*z**6*k1(z)/((1-q)**2+(d*q)**2))/384

def R(x,g,v,n=28): return (4*g*v/tc(v)/x)**3*kernel(x,g,n)

def depth(start,g,v,n=28):
    # x=M/T. Stop at x=10^5 and append contact tail.
    a=np.log(sorted(set([start]+[x for x in (2,5,10,20,40,80,200,1.e5) if x>start])))
    b=quad(lambda t:R(np.exp(t),g,v,n),a[0],a[-1],points=a[1:-1],epsabs=1e-12,epsrel=1.e-7)[0]
    return b+(4*g*v/tc(v)/1e5)**3/3

def case(g,v,n):
    # Start the broken-phase calculation at M/2 or colder.
    m=4*g*v
    dh=depth(2,g,v,n)
    dc=depth(25,g,v,n)
    if dh<3: return [dh,dc,0.,0.,0.]
    tmin=m/brentq(lambda x:depth(x,g,v,n)-3,2,10000)
    xdec=brentq(lambda x:R(x,g,v,n)-1,5.,1e4)
    return [dh,dc,tmin,m/xdec,xdec]

print('Numerical GeV. Zero denotes no forecast when depth < 3.')
print('v g M Gmu Tc D(M/2) D(M/25) Tstart(D=3) Tdec M/Tdec')
fmt=lambda a:' '.join('%.5g'%x for x in a)
for g in (.1,.03,.003,.001):
    for v in ([1e11,1e13,1e14] if g>=.03 else [1e14]):
        b=np.array(case(g,v,28))
        c=np.array(case(g,v,44))
        assert np.allclose(b,c,rtol=2.e-6,atol=1.e-13)
        print(fmt([v,g,4*g*v,pi*(v/P)**2,tc(v),*b]))
        if g>=.03: assert b[0]>=3 and b[4]>5
print('28 and 44 nodes per panel agree within 2e-6 relative + 1e-13 absolute')
print('g for D(M/2)=3 at v=1e14',fmt([brentq(lambda g: depth(2,g,1e14)-3,1.e-5,.1)]))
print('earlier ALL-fermion contact 165 vs here 169')
for v in (1.e7,1.e14): print(fmt([v,tc(v)*(169/165)**(1/3),tc(v)]))
print('number ratio at depth 3',fmt([tanh(3)]))
# Uniform lower sum over the upper half of the resonance on the entire rectangle.
g0=A(3)/100
dmax=(A(1)/10)**2*244/(24*A.pi())
cm=2*25*169*pl/(256*A.pi()**3*(A(166)/100)*A(112).sqrt())
fac=cm*64*g0*24*A.pi()/(10**14*244*384)
tot=A(0)
for j in range(20,120):
    u=A(j)/10
    z=(u+A(1)/10)*(1+dmax).sqrt()
    tot+=u**3*(A.pi()/(2*z)).sqrt()*(-z).exp()/10
lower=fac*tot/((1+(1+dmax).sqrt())*(1+(1+dmax)**2))
assert lower>3
print('Arb D lower sum for rectangle, x in [2,12]',lower.str(9))
