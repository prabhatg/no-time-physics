"""Finite-width reciprocal log and one-pole impulse on three particles."""
import numpy as np
from scipy.special import k0,k1
from math import pi,sqrt
from flint import arb as A,ctx
import z3 as z
ctx.prec=160
w=.05; a=.25; p=32.; G=2*pi/(8*np.log(2)/3); E=1/(4*G)
m=sqrt(13.2910390806844); W=114.541400359016
sig2=w*w*(1/3-2/pi**2)
rms=pi/(2*w)
print('incident x-width, momentum rms',round(sqrt(sig2),8),round(rms,8))
print('body, angle rms, width at unit drift')
for g in [p,E,320,6400]:
    print(g if g!=E else 'source',round(rms/g,8),round(sqrt(sig2+(rms/g)**2),8))
def grid(n):
    xx,wt=np.polynomial.legendre.leggauss(n)
    wt=wt*np.cos(pi*xx/2)**2
    assert abs(sum(wt)-1)<1e-12
    coords=(w*xx[:,None]+1j*w*xx[None,:]).ravel()
    return coords,(wt[:,None]*wt).ravel()
def calc(n,b,K):
    s,wt=grid(n)
    pair=s[None,:]-s[:,None]
    def field(d):
        r=abs(d)
        return np.log(r)-K*k0(m*r) if K else np.log(r)
    base=field(b+pair)
    def one(shift):
        t=b+pair+shift
        dist=abs(t)
        v=np.exp(-1j*p*(field(t)-base))
        f=-p*(1/dist+(K*m*k1(m*dist) if K else 0))*t/dist
        return np.sum(v*wt,axis=1),f
    def cost(f,g):
        # One incoming packet gets f, the other gets g, source gets their negative sum.
        # Conditional independence at fixed source. Second moments include correlations.
        k1=np.sum(f*wt,axis=1)
        k2=np.sum(g*wt,axis=1)
        ks2=np.sum((f.real**2+g.real**2)*wt,axis=1)+2*k1.real*k2.real
        driftS=sig2+(rms**2+np.sum(wt*ks2))/E**2-2*np.sum(wt*s.real*(k1+k2).real)/E
        driftP=sig2+(rms**2+np.sum(wt[:,None]*wt*f.real**2))/p**2+2*np.sum(wt[:,None]*wt*f.real*s.real)/p
        return sqrt(np.sum(wt[:,None]*wt*f.real**2))/p,sqrt(np.sum(wt*ks2))/E,sqrt(driftP),sqrt(driftS)
    cohs=[]
    for j in range(5):
        angle=pi*j/8
        u,f=one(a*np.exp(1j*angle))
        v,g=one(-a*np.exp(1j*angle))
        if j==0: costs=cost(f,g)
        cohs.append(np.sum(wt*u*v))
    avg=np.dot([1,2,2,2,1],cohs)/8
    return np.array([avg.real,avg.imag,min(map(abs,cohs)),max(map(abs,cohs)),*costs])
print('b weight avg_X avg_Y minV maxV kickP_x kickS_x driftP_x driftS_x max_diff')
for b in [2,4,8,10]:
    for k in [0,W]:
        lo=calc(12,b,k); hi=calc(20,b,k)
        diff=max(abs(hi-lo))
        print(b,int(k>0),*(f'{q:.9g}' for q in hi),f'{diff:.3g}')
        assert diff<1e-7
# Necessary launch and noncentral deflection conditions.
u,q,t=z.Reals('u q t')
def check(name,*cs):
    s=z.Solver();s.add(*cs);r=s.check(); print(name,r);assert r==z.unsat
check('small b impossible',u>=20*q,q>314,t>=2,t<=800000,
      1359*u*(t-z.RealVal('.1'))<=10*((t+z.RealVal('.1'))**2+z.RealVal('.01')))
check('finite product cap',u>=20*q,q>0,t>=800000,u<=t,20*q*u>t*t)
AG=2*A.pi()/(8*A(2).log()/3)
assert 4*AG>A('13.59') and 4*AG<14
B=A(10)**6; PE=A(320); SE=A(6400)
assert A.pi()/A('.1')<PE/10 and 20*PE<=SE
# Upper bound zK1(z) ≤ 2 exp(-z/sqrt(2)) for z=m r.
mult=1+2*A('115')*(-3*(B-1)/A(2).sqrt()).exp()
for coeff in [4*AG*SE,8*AG*PE]:
    t=coeff*mult/(B-1)
    print('far max kick',f'{float(t):.9g}')
    assert t<A('.1')
# relaxed 2p(4GE) W K0, times n; b>=800000 and m>3
limit=A(800000)
per=2*14*115*limit**2/20
logmax=(A('1e12')*per).log()-3*(limit-1)
print('all designs 1e12 trace-distance bound log10',f'{float(logmax/A(10).log()):.9f}')
assert logmax/A(10).log() < -1000000
C=A('12.5')/(8*A(2).log()/3)
assert 2*C*(A(2).sqrt()/(limit-1)+1/(limit-1)**2)<1
five=(A('1e12')*per/115).log()-A(2).sqrt()*(limit-1)
assert five/A(10).log() < -490000
print('five-mass 1e12 trace-distance bound log10',f'{float(five/A(10).log()):.9f}')
