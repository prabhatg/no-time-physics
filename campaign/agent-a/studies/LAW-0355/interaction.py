"""O(lambda) at fixed common subtractions, with independent H readouts."""
from math import sqrt, pi, log, atan, atanh, sin, cos, fsum
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import norm

X=(1.,1.,4.)
Y=(0.,3.,3.)
n=len(X)
D=(4*log(4)-6*log(3))/(48*pi**2)
rho0=(16*log(4)-18*log(3))/(16*pi**2)
def quad1(f,a,b):
    return quad(f,a,b,epsabs=1e-12,epsrel=5e-13,limit=120)[0]

def beta(x,s):
    if x==0:return 1.
    return sqrt(max(0,1-4*x/s))

# Integrate after changing variables to beta. Derivatives at x=0 are right limits.
def primitive(x,S,which,derivative=False):
    if which=='F':
        p=lambda t:15*t-35*t**3+21*t**5
        dp=lambda t:15-105*t*t+105*t**4
        c=-1/(6240*pi**2)
    else:
        p=lambda t:5*t**3-4*t**5
        dp=lambda t:15*t*t-20*t**4
        c=1/(1440*pi**2)
    if x==0:return c*(-2*S*dp(1.) if derivative else S*S*p(1.)/2)
    if derivative:
        return -16*c*x*quad1(lambda t:dp(t)/(1-t*t)**2,0,beta(x,S))
    return 32*c*x*x*quad1(lambda t:t*p(t)/(1-t*t)**3,0,beta(x,S))

def h_channel(x,S):
    return (-8*S*beta(x,S)**3/3+
            quad1(lambda s:4*beta(x,s)**3/3+2*beta(x,s),4*x,S))/(96*pi**2)

def finite_log(x,s):
    # Re integral_0^1 log(1−s r(1−r)/x−i0) dr
    if s<4*x:
        y=sqrt(4*x/s-1)
        return -2+2*y*atan(1/y)
    b=beta(x,s)
    return -2+2*b*atanh(b)

def trace(K,S):
    def ab(s):
        a=sum(x*finite_log(x,s) for x in K if x)/n
        b=sum(x*beta(x,s) for x in K)/n
        return a*b/s
    knots=sorted({4*x for x in K if x and 4*x<S}|{S})
    # Resolve both sides of each square-root threshold.
    out=0.
    for l,h in zip(knots,knots[1:]):
        out+=quad1(lambda q:2*(h-l)*sin(q)*cos(q)*ab(l+(h-l)*sin(q)**2),0,pi/2)
    return -n*out/(208*pi**4)

def j_gain(S):
    def area(x,j):return quad1(lambda s:s*j(beta(x,s)),4*x,S)
    return -(sum(area(x,lambda b:b**3/3) for x in X)+
             sum(area(y,lambda b:b-b**3/3) for y in Y))/(96*pi**2)

def power(z):
    c=norm.ppf(.975)
    return norm.cdf(-c-z)+norm.sf(c-z)

# Euclidean propagator difference, before differentiating the determinant.
# det(Bpi+t)−det(B0+t)=4 so no near-cancellation of elementary poles.
Ip=quad1(lambda t:-4*(3*t+3)/((t+3)*(t*(t+3)**2+4)),0,float("inf"))/(48*pi**2)
assert abs(Ip-D)<1e-14
print('Delta rho_free d_rho_periodic d_rho_antiperiodic')
print(*('%.10g'%t for t in (D,rho0,n*D**2,-n*D**2)))
for S in (32.,128.,512.):
    F,H=[fsum(primitive(x,S,k) for x in X)-fsum(primitive(y,S,k) for y in Y) for k in ('F','H')]
    prior={32:(.0108875842488,.0123095062988),128:(.0142616515992,.0145594350814),512:(.0149965327575,.0150683779435)}[S]
    assert max(abs(F-prior[0]),abs(H-prior[1]))<1e-9
    print('S F_free H_free dF_dlambda_trace_pi dF_dlambda_trace_periodic H_pi_per_j_gain')
    tx,ty=trace(X,S),trace(Y,S)
    print(*('%.10g'%t for t in [S,F,H,tx,ty,j_gain(S)]))
    for x in (1.,3.,4.):
        for endpoint in (0.4,2.,5.,20.,80.):
            # Compare the finite logarithm with the Feynman parameter integral.
            s=x*endpoint
            leaves=[0.,.5] if s<4*x else [0.,(1-beta(x,s))/2,.5]
            explicit=2*sum(quad1(lambda r:log(abs(1-s*r*(1-r)/x)),l,h) for l,h in zip(leaves,leaves[1:]))
            assert abs(explicit-finite_log(x,s))<1e-10
    print('subtraction dF_pi dH_pi dF_relative dH_relative')
    for name,dx,dy in [('periodic',D,0.),('antiperiodic',0.,-D)]:
        def deriv(K,dx):
            df=dx*sum(primitive(x,S,'F',True) for x in K)+trace(K,S)
            dh=dx*sum(primitive(x,S,'H',True) for x in K)
            alt=dx*sum(h_channel(x,S) for x in K)
            assert abs(alt-dh)<=max(1e-7*abs(dh),1e-12)
            return df,dh
        fx,hx=deriv(X,dx)
        fy,hy=deriv(Y,dy)
        print(name,*('%.10g'%t for t in [fx,hx,fx-fy,hx-hy]))
        if name=='periodic':ft,ht=fx,hx
        else:assert hx==0
    print('lambda delta_relative_rho delta_F_pi delta_H_pi delta_H_relative_minus_delta_rho')
    for lam in (0.,.01,.1,.5,1.):
        print(lam,*('%.10g'%t for t in [lam*n*D**2,lam*ft,lam*ht,lam*(ht-n*D**2)]))
    if S==128.:
        delta=.1*ht
        z=abs(delta)/1e-5
        z80=brentq(lambda v:power(v)-.8,1,4)
        print('primary z power sigma80 raw_current_gain_mimic power_after_pole_refit')
        print(*('%.10g'%t for t in [z,power(z),abs(delta)/z80,delta/j_gain(S),power(0)]))
        assert abs(power(0)-.05)<1e-12
        assert abs(delta-j_gain(S)*(delta/j_gain(S)))<1e-15
print('subtraction relative_vacuum_derivative matched_determinant_derivative')
def I(x):return x*(log(x)-1)/(16*pi**2) if x else 0.
for name,K in [('periodic',Y),('antiperiodic',X)]:
    c=sum(map(I,K))/n
    dX=sum(map(I,X))/n-c
    dY=sum(map(I,Y))/n-c
    exact=n*(dX*dX-dY*dY)
    naive=2*(sum(dX*(I(x)-c) for x in X)-sum(dY*(I(x)-c) for x in Y))
    assert abs(naive-2*exact)<1e-16
    print(name,'%.10g %.10g'%(exact,naive))
