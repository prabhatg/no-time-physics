"""Transfer, reversal, echo and sampling controls. No new measurements."""
from score import u,c,g,w,dt,D,grad,exp,expm1,sin,pi,log1p
from math import sqrt,ceil,cos,log
from fractions import Fraction as F
from itertools import product
r=-expm1(-u)
print('clock echo, one-layer variance and independent two-layer blocks')
for q in (r,.01,.2):
    print('veto %.9g differential count variance %.9g min mean Ramsey ratio %.9g maximally balanced echo ratio %.9g'%(q,2*q*(1-q),.5-q,1.5+q))
# Unbiased random readout thinning at fixed stop. Labels are never fed back.
for s in (F(1),F(3,4),F(1,2)):
    p=F(4,5)
    # one common source with opens X shared exactly on both arms
    E=E2=EXY=F(0)
    for x,j,k in product(range(2),repeat=3):
        prob=p**x*(1-p)**(1-x)*s**(j+k)*(1-s)**(2-j-k)
        E+=prob*x*j/s
        E2+=prob*(x*j/s)**2
        EXY+=prob*x*x*j*k/s**2
    assert E==p and E2-E*E==p*(1-p)+p*(1-s)/s and EXY-E*E==p*(1-p)
    print('read retention',s,'mean',E,'variance',E2-E*E,'cross covariance',EXY-E*E)
# Clock fluctuation vs relay waiting. A path of length 1m along a designated line.
print('1m local scale fractional change %.9g far one-way excess s %.9g single-path timing sd s %.9g'%(expm1(u),expm1(2*u)/c,sqrt(dt/c*(-expm1(-2*u)))*exp(2*u)))
for q in (.1,.01,.001,.0001,r):
    # Compute difference in expected waits avoiding cancellation.
    diff=q*q*(2-q*q)/(1-q)**2
    print('veto %.8g difference per edge iid minus accumulator %.10g'%(q,diff))
# Same-site and retarded correlations for a tuned, linear, independent path pair.
d=3.9e-6; T=20.0207
phi=w*dt
for vel in (1.,300.):
    L=round(c/vel)
    k=ceil(d/(c*dt*sqrt(L*L-1)))
    lag=k*L*dt
    # Upper correction from rounding log1p is negligible. Verify at small integer scales.
    fwd=lag*D()
    back=T*D()
    print('copy tuned v %.7g m/s k %.7g lag %.9g s fwd deficit %.9g backward C %.9g'%(c/L,k,lag,-expm1(-fwd),exp(-back)))
for speed in (1,-1):
    for L,k,n in product((2,3,5),(1,3),(5,11,19)):
        a={(speed*(i//L),i) for i in range(n)}
        b={(speed*(i//L)-k,i-k*L) for i in range(n)}
        assert len(a-b)==(min(n,k*L) if speed>0 else n)
print('36 finite route reversals passed')
# With a fixed vertical offset, a straight path can be correlated instead by a purely temporal copy.
# For delay l<L, disjoint site labels occupy l unmatched slots at each transition for either sign.
for sign,L,l in product((1,-1),(7,8),(1,2,3)):
    n=100*L
    a={(sign*(i//L),i) for i in range(n)}
    b={(sign*(i//L),i-l) for i in range(n)}
    assert len(a-b)==100*l
print('12 same-site delays below one residence passed')
# Mismatch for a direct across-arm copy with the minimum light travel time (far longer than the residence).
print('3.9 micrometre light time %.10g s, one-site residence at 1m/s %.9g s'%(d/c,c*dt))
# Coarse matter response: distribution of independent effective mass fractions
for n in (1,5,7,133):
    print('pieces',n,'D %.9g C(20.0207) %.9g'%(D(omega=w/n)*n,exp(-D(omega=w/n)*n*T)))
# Treatment of unequal loads and direction. Finite Newtonian gradient.
print('Omega negative displacement %.9g positive %.9g rad/s'%(grad(-d)[0],grad(d)[0]))
print('fixed-site phase error bound %.10g rad, visibility deficit <= %.9g'%(2*phi,2*phi*phi))
# Fixed translated Poisson components. For a delay at least L, any match
# needs the sign of displacement to agree with that of the sweep.
cases=0
for L in range(1,8):
    for lag in range(L,8*L+1):
        for k in range(-9,10):
            possible=[any(s*(n//L-(n-lag)//L)==k for n in range(L)) for s in (1,-1)]
            assert sum(possible)<=1
            cases+=1
print('direction disjointness',cases)
# Exact characteristic function on two finite rails. Shared part travels
# one site per layer to the right, other part to the left. Enumerate ORs.
import cmath
cases=0
for steps,sign,a,b,angle in product((2,3),(1,-1),(.7,.97),(.65,.89),(.03,.65)):
    ids=[(j,side,k) for j in range(steps) for side in (0,1) for k in (-1,1)]
    tag={(j,side,k):(sign*j-side*k,j-side,k) for j,side,k in ids}
    labels=sorted(set(tag.values()))
    attr=lambda k:a if k==1 else b
    result=0j
    for bits in product((0,1),repeat=len(labels)):
        z=dict(zip(labels,bits))
        prob=1.
        for lab,bit in z.items():
            p=attr(lab[-1])
            prob*=p if bit else 1-p
        count=sum((1-2*side)*z[tag[j,side,-1]]*z[tag[j,side,1]]
                  for j in range(steps) for side in (0,1))
        result+=prob*cmath.exp(1j*angle*count)
    upper=(1-4*a*b*(1-attr(-sign))*sin(angle/2)**2)**steps
    assert abs(result)<=upper+1e-12
    cases+=1
print('two translated streams exact enumerations',cases)
print('at least one direction, 20 s contrast at most %.9g, 20.0207 s %.9g'%(exp(-20*D(y=.5)),exp(-T*D(y=.5))))
