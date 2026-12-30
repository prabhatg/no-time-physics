"""Exploratory equal-endpoint twin paths. Lag and durations in units T.
An exact retarded update on each constant-rapidity element approximates
the finite ramp. The stable formula evaluates small clock excess directly.
"""
from math import exp,expm1,sinh,cosh,fsum,sqrt
from score import hb,me,q,c
def route(u,stays,w=0,n=1):
    leg=[0,u,-u,u,-u,0]
    seq=[]
    for i,(a,b) in enumerate(zip(leg,leg[1:])):
        if w:
            seq.extend((a+(b-a)*(j+.5)/n,w/n) for j in range(n))
        if i<4:
            seq.append((b,stays[i]))
    # X0 and X1 of the moving contact. Z≡Y0−1 and V≡Y1 are stored.
    Z=V=0.; dh=[]; times=[]; distances=[]
    for eta,L in seq:
        C=2*sinh(eta/2)**2
        S=sinh(eta)
        gap=Z+C+Z*C-V*S
        assert gap>=-1.e-13
        F=-expm1(-L)
        dh.append(gap*F)
        times.append(L*(1+C))
        distances.append(L*S)
        Z+=F*(C-Z)
        V+=F*(S-V)
    dh.append(Z) # rest recovery to infinity
    return fsum(dh),fsum(times),fsum(distances)
A=(1,1,1,1);B=(.5,1,1.5,1)
def pair(eta,w=0,n=1,scale=1):
    a,b=[route(eta,[t*scale for t in ls],w*scale,n) for ls in [A,B]]
    assert abs(a[1]-b[1])<1e-12*scale and max(abs(a[2]),abs(b[2]))<1e-12*scale
    return a[0],b[0],a[0]-b[0]
for eta in [.1,.6]:
    print('L=1 unit eta',eta,'abrupt H_A H_B delta',*['%.10g'%x for x in pair(eta)])
    old=None
    for n in [100,200,400,800]:
        t=pair(eta,.05,n)
        print('ramp .05 steps %d H_A %.11g H_B %.11g diff %.11g'%(n,*t))
        if old:
            rich=t[2]+(t[2]-old)/3
            if n>=400:assert abs(rich-prev)<1e-10
            prev=rich
        old=t[2]
    assert abs(pair(-eta,.05,100)[2]-pair(eta,.05,100)[2])<1e-13
# A serious test of the microsecond tail. Both arms have the same five
# ramps (50 ns proper each) and the same free dwell budget (4 us).
T=1e-6
Tc=hb/me
f=(Tc-q*Tc)/(T-q*Tc)
print('coasting electron reference T_C %.10g tail weight %.10g'%(Tc,f))
for eta in [.001,.01,.1,.6]:
    a,b,d=pair(eta,.05,800)
    t=f*d*T
    print('eta %g |beta| %.9g half-leg mismatch m %.9g time difference s %.10g radar equivalent m %.9g phase rad %.10g rest energy diff eV %.10g'%(eta,sinh(eta)/cosh(eta),.5*T*c*sinh(eta),t,c*t/2,t/Tc,f*me*d))
# A slow time-stretched sequence with same velocity extrema
for k in [.2,.5,1,2,5,10]:
    print('time scale %.2g lag units, delta H %.10g'%(k,pair(.1,.05,800,k)[2]))
# Independent analytic integration using two null components. For each leg
# W = Y± exp(∓eta), W' = 1 − (1 ± eta') W. Integrate W−1.
def exact(u,stays,ramp,scale):
    v=[0,u,-u,u,-u,0]
    val=[]
    for sign in (1,-1):
        X=0 # W-1
        sums=[]
        for i,(x,y) in enumerate(zip(v,v[1:])):
            length=scale*ramp
            r=sign*(y-x)/length
            a=1+r
            if abs(a)<1e-4:
                J=length*fsum((-a*length)**k/factorial(k+1) for k in range(9))
                M=length**2*fsum((-a*length)**k/factorial(k+2) for k in range(9))
            else:
                J=-expm1(-a*length)/a
                M=(length-J)/a
            sums.append(X*J-r*M)
            X=X*exp(-a*length)-r*J
            if i<4:
                L=stays[i]*scale
                sums.append(-X*expm1(-L))
                X*=exp(-L)
        sums.append(X)
        val.append(fsum(sums))
    return sum(val)/2
from math import factorial
def delta(k,u=.1):
    return exact(u,A,.05,k)-exact(u,B,.05,k)
for k in [.2,.5,1,2,5,10]:
    v0=pair(.1,.05,400,k)[2]
    v1=pair(.1,.05,800,k)[2]
    assert abs(v1+(v1-v0)/3-delta(k))<1e-11
    print('analytic scale %.2g H delta %.11g two-pole phase %.11g rad'%(k,delta(k),delta(k)*T*f/Tc))
lo=.5;hi=2.
for _ in range(50):
    mid=(lo+hi)/2
    if delta(mid)<0:lo=mid
    else:hi=mid
print('phase zero bracketed near %.10g for eta=.1 and .05 ramp'%(hi))
