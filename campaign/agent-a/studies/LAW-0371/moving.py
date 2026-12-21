"""Synthetic conserved exchange, finite count ruler, phases and radiation."""
from math import pi,log,sqrt,exp
from numpy.polynomial.legendre import leggauss
import numpy as np
cases={int(t[0]):float(t[4]) for t in [s.split() for s in open('balance.log')] if len(t)==11 and t[1]=='8'}
assert 16 in cases and 20 in cases
def coeff(a,v):
    G=1/(1-v*v)
    C=G*(1+v*v)
    return 1+2*a*v*v*G*G,1+a*(C-1)/2
def overlap(R,d,P,Q,n):
    # exterior, axial baseline. Integrate shells once around each center.
    x,w=leggauss(n)
    ans=0.
    for e in (1,-1):
        r=R-e*d/2
        s=d/2+(1-d/2)*(1+x[:,None])/2
        c=d/(2*s)
        y=c+(1-c)*(x[None,:]+1)/2
        rad=np.sqrt(r*r+2*e*r*s*y+s*s)
        line=2*np.arctanh(s/(r+rad))
        value=2*Q*(1-s)/rad-(P+Q+(P-Q)*y*y)*line
        ans+=np.sum(w[:,None]*w[None,:]*s*s*(1-d/2)*(1-c)/4*value)
    return 4*pi*ans
def center(R,P,Q):
    # full diamond combines both hemispheres. <P2(cos) / radius> = l^2/(5R^3)
    return -P/R - (P-Q)/(45*R**3)
def piece(R,P,Q,n):
    d=.8
    h=(center(R-d/2,P,Q)+center(R+d/2,P,Q))/2
    x=d/2
    f=(1-x)**3*(1+x)
    return d*h+2*(overlap(R,d,P,Q,n)/(2*pi/3)-4*h*f)/(-2*(1-x)**2*(1+2*x))
def ruler(P,Q,pieces,n):
    return sum(piece(pieces*1.6+.8*(i+.5),P,Q,n) for i in range(pieces))/(P*log(1.5))
def body(a,v):
    # Source rest frame. Probe is co-moving dust. Boost matter first to check.
    g=1/sqrt(1-v*v)
    B=np.eye(4);B[0,0]=B[3,3]=g;B[0,3]=B[3,0]=g*v
    S=np.diag([-1.,1,1,1])
    def source(e,p=0):
        return np.diag([e,p/3,p/3,p/3])
    def exchange(x):
        t=B@x@B.T;z=B@source(1)@B.T
        gr=2*np.sum((S@t@S)*z)-np.trace(S@t)*np.trace(S@z)
        return (1-a/2)*gr+a/2*np.trace(t)*np.trace(z)
    closed=source(10,-2)+source(2,2)+source(3)
    excited=source(10,-2)+source(2,2)+source(2.25)+source(.5)+source(.25)
    vals=[exchange(x) for x in (closed,excited,excited-source(.25),source(16)-source(1),source(16),source(10)+source(2,2)+source(3))]
    P,Q=coeff(a,v)
    assert max(abs(x-y*P) for x,y in zip(vals,[15,15,14.75,15,16]))<1e-10
    assert vals[-1]>vals[0]+1.9 and vals[4]>vals[0]+.99
    # Retarded denominator cancels in ratio to GR for both angular positions
    for perp in [0,v*v]:
        geo=(1-v*v)/sqrt(1-perp)
        other=((1-a/2)*(1-v*v)**2+(a/2)*(1+v*v)**2)/((1-v*v)*sqrt(1-perp))
        assert abs(other/geo-P)<1e-12
    return vals
def power(a):
    # eij=diag(1,-1,0) at unit frequency. Suppress common radial factor.
    x,w=leggauss(12)
    tot=np.zeros(3)
    for z,wt in zip(x,w):
        for phi in np.arange(24)*pi/12:
            n=np.array([sqrt(1-z*z)*np.cos(phi),sqrt(1-z*z)*np.sin(phi),z])
            U=np.diag([1.,-1,0]);j=U@n;r=j@n
            X=np.sum(U**2)-2*(j@j)+r*r/2
            proj=np.eye(3)-np.outer(n,n)
            TT=proj@U@proj+proj*r/2
            assert abs(X-np.sum(TT**2))<1e-12
            tot+=wt/48*np.array([2*X,(r+np.trace(U))**2/2,(n@n+3)**2/2])
    assert np.allclose(tot,[8/5,2/15,8],atol=1e-12,rtol=0)
    return 1-a/2+a*tot[1]/tot[0],a*tot[2]
print('p v P Q one eight then closed recorded leaked bound unbound missing_wall_stress')
for p in [0,16,20]:
    a=cases.get(p,0)
    for v in [0,.1,.3]:
        P,Q=coeff(a,v)
        fractions=[]
        for num in (1,8):
            val=ruler(P,Q,num,32)
            assert abs(val-ruler(P,Q,num,18))<1e-10
            fractions.append(val)
        assert abs(fractions[-1]-1)<.003 and abs(fractions[0]-1)>.1
        print(p,v,*['%.12f'%y for y in (P,Q,*fractions,*body(a,v))])
    print('power_GR_ratio pure_trace_strength',p,*['%.12g'%w for w in power(a)])
    print('illustrative annual pair amplitude',p,'%.10g'%(4*a*.0012*.0001))
    # Known reference, photon and material phase ratios. Shared hbar=1 input.
    for gap in (1.,2.):
        phase=gap*(1-1e-4*coeff(a,.3)[0])*2
        print('gap phase_radians transition_probability',gap,'%.11g %.11g'%(phase,np.sin(phase/2)**2))
        assert abs(np.sin((phase+2*pi)/2)**2-np.sin(phase/2)**2)<1e-12
    for w in [1,3]:
        # H=p^2*w^2/2+x^2/2, force vertex amplitude sqrt(a/2).
        print('omega static_charge_sq fluctuation',w,'%.12g %.12g'%(a/2,a/2*w/2*(1+2/(exp(w)-1))))
