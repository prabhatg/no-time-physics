"""Independent all-pass audit. Units hbar=g=v=1. No fitting or random samples."""
import cmath
from math import pi, sin, atan, cos, hypot, prod, tan
from itertools import product


def amp(e, roots):
    return prod((e-z.conjugate())/(e-z) for z in roots)


def delay(e, roots):
    return sum(-2*z.imag/abs(e-z)**2 for z in roots)


def filters(n, p=0):
    a=1/sin(pi/(4*n))
    shift=p*p/(hypot(1,p)+1)
    plus=[a*cmath.exp(-1j*pi*(j+.25)/n)+shift for j in range(n)]
    return a,plus,[-z.conjugate() for z in plus]


def ratio(n,e,p=0):
    a,plus,minus=filters(n,p)
    return amp(e,plus)/amp(e,minus)


def R(x):
    return (x-1j)/(x+1j)


def close(x,y,eps=1e-10):
    assert abs(x-y)<eps, (x,y,eps)


trials=0
for n in range(1,13):
    a,plus,minus=filters(n)
    for roots in (plus,minus):
        assert all(z.imag<0 for z in roots)
        close(delay(0,roots),1)
    for i in range(-100,101):
        e=a*i/50
        close(abs(amp(e,plus)),1)
        close(abs(amp(e,minus)),1)
        close(ratio(n,e),R((e/a)**(2*n)))
        trials+=1
    def curvature(h):
        return 2*cmath.phase(-ratio(n,0,h))/h**2
    close((4*curvature(.002)-curvature(.004))/3,-2,1e-8)
print('factorizations',trials,'shared delays and curvatures checked n=1..12')
print('n  A/g  max-error-rad(B=g)  min-visibility  min-after-4-common-uses')
for n in range(1,5):
    a,_,_=filters(n)
    angle=atan((1/a)**(2*n))
    print(n,'%.8f %.9g %.11f %.11f'%(a,2*angle,cos(angle),cos(min(pi/2,4*angle))))
# Equality construction for the worst-case common-packet and fresh-packet bounds.
count=0
for n,B,N in product(range(1,6),(.5,1.,2.,4.,10.),range(1,13)):
    a,_,_=filters(n)
    angle=atan((B/a)**(2*n))
    b=B if N*angle<=pi/2 else a*(tan(pi/(2*N)))**(1/(2*n))
    assert b<=B+1e-11
    common=abs((ratio(n,0)**N+ratio(n,b)**N)/2)
    fresh=abs((ratio(n,0)+ratio(n,B))/2)**N
    close(common,cos(min(pi/2,N*angle)))
    close(fresh,cos(angle)**N)
    count+=1
print('sharp common and fresh examples',count)
# Equal input energy and transverse-momentum marginals, different correlations.
xs=[-2,-1,0,1,2]
for u in (.25,.5,1.,2.):
    corr=sum(ratio(1,u*i,u*i) for i in xs)/len(xs)
    uncorr=sum(ratio(1,u*i,u*j) for i,j in product(xs,repeat=2))/len(xs)**2
    close(corr,-1)
    assert abs(uncorr)<1-1e-5
    print('spacing %.2f correlated %.7f product %.7f'%(u,abs(corr),abs(uncorr)))
for p in (0,.25,.5,1,2):
    a,plus,minus=filters(1,p)
    d=hypot(1,p)
    for e in (-p,p):
        close(delay(e,plus)-delay(e,minus),2*e/d)
    for e in xs:
        close(ratio(1,e,p),R((e*e-p*p)/(2*d)))
print('off-shell differential delay checked')
# Compact pulse duration bound, T in hbar/g. Midpoint means cross-check
# the integral for the optimal relaxed spectral-density constraint.
for n in (1,2):
    a,_,_=filters(n)
    for T in (1,2,4,8):
        r=pi/(T*a)
        def integral(M):
            return sum(1/(1+((i+.5)*r/M)**(-4*n)) for i in range(M))/M
        l=integral(8192)
        close(l,integral(16384),1e-8)
        simple=.5/(1+(2/r)**(4*n))
        assert l>=simple
        print('n=%d T=%d wrong-port simple >= %.8g density-relaxed >= %.8g'%(n,T,simple,l))
