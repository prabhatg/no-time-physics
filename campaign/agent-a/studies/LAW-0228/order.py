"""A finite phase stencil read from two disjoint wings. No simultaneous-v tag."""
from flint import arb as A,ctx
from itertools import product
ctx.prec=200
def H(z,U,V):return z*z*(1+2*(U-z)*(V-z)/(U*V-z*z))
# Parent LAW-0227 flat incoming intersection inverse.
def solve(U,V,J,outer):
    if J>=min(U,V)**2:return A(0)
    l=A(0);r=min(U,V)
    for _ in range(85):
        z=(l+r)/2
        test=H(z,U,V)
        if test<J:l=z
        elif test>J:r=z
        else:
            eps=A('1e-30')
            assert H(z-eps,U,V)<J and H(z+eps,U,V)>J
            l,r=z-eps,z+eps
            break
    z=l if outer else r
    return (U-z)*(V-z)/z
def fmt(x):return '%.10g'%float(x)
r=A(1)/4
g2=4*r*r
Nbeat=A(16)
print('kappa v_shift exposure exponent, clock_rel length_rel phase_abs sine_error, signs95, geom_01, total_01')
for kap,off in product([0,1,-1],[0,1,-1]):
    k=A(kap)/4
    v=A(off)/20
    U=1+2*v-r*r
    V=1-2*v-r*r
    R=1-2*v-r*r+k*r*r
    S=1+2*v-r*r+k*r*r
    z=(U+V+g2-((U+V+g2)**2-4*U*V).sqrt())/2
    J=H(z,U,V)
    assert abs(solve(U,V,J,True)-g2)<A('1e-23')
    phase=-Nbeat*(U+V+R+S-4+g2)
    assert abs(phase+A(kap)/2)<A('1e-40')
    assert min(U**2,V**2,R**2,S**2,J)>A('.1')
    for a in [6,9,12,15]:
        # Seven (possibly overlapping) Poisson counts and one binary sign panel.
        # Seven count failures of 2/560 each; sign failure 2/80.
        eps=(30*A(560).log()/(A(10)**a)).sqrt()
        assert eps<1
        lo,hi=(1-eps).sqrt(),(1+eps).sqrt()
        gaplow=solve(U*lo,V*lo,J*(1+eps),False)
        gaphigh=solve(U*hi,V*hi,J*(1-eps),True)
        length=max(1-(gaplow/(hi*g2)).sqrt(),(gaphigh/(lo*g2)).sqrt()-1)
        clock=max(1-(lo/hi).sqrt(),(hi/lo).sqrt()-1)
        # measured (U+V+R+S-2*(A0+B0)+g^2)/A0, using a measured frequency in A0 units
        left=(U+V+R+S)*lo-4*hi+gaplow
        right=(U+V+R+S)*hi-4*lo+gaphigh
        err=max(abs(-Nbeat*m/q-phase) for m,q in product([left,right],[lo,hi]))
        for M in [10**4,10**6]:
            rad=(2*A(80).log()/M).sqrt()/A('.8')
            sign=int(abs(phase.sin())>err+rad) if kap else 0
            print(kap,off,a,M,*map(fmt,[clock,length,err,rad]),sign,int(err<A('.01')),int(err+rad<A('.01')))
# example of hidden lengths and phase stand-ins
print('geometry rival: choose k=.25, r=.25 or flat, r^2 adjusted to match the SUM')
k=A(1)/4
r2=r*r*(1-k/2)
assert -4*r2==-4*r*r+2*k*r*r
print('flat rival r',fmt(r2.sqrt()),'complete-record overlap test remains necessary')
print('efficiency, dephasing and unwrapping controls',fmt(A('.8')*A('.5').sin()),0,fmt((A.pi()-A('.5')).sin()))
