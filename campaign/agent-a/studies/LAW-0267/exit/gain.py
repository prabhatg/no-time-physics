from math import exp,expm1,pi,sqrt,log
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G=1555848.307
M=2.435e18
m=9059.32
f=sqrt(.938272*M)
H=G**2/(sqrt(3)*M)
g=m**3/(32*pi*f**2)/H
Y=log(1e8)
target=.0874414
coef=32*pi**2*(G/m)**4
def show(label,*vals):print(label,*['%.10g'%v for v in vals])
def F(u):return expm1(u)/u if u else 1
def sweep(q,u,tol=1e-10):
    # independent variable is the logarithmic density drop, r is log dust fraction
    def rhs(y,s):
        r,n=s
        D=4-exp(r)
        v=u*exp(r-y/2)
        loss=q*exp(y/2)*F(v)
        return 1-(3+loss)/D,1/D
    sol=solve_ivp(rhs,[0,Y],(0,0),method='DOP853',atol=tol*.01,rtol=tol,max_step=.5,first_step=min(1e-4,.01/(q*F(u))))
    assert sol.success and sol.y[0].max()<=0
    return sol.y[1,-1]-Y/4
for u in [0.,.01,.1,1.,2.,4.,6.,8.,10.,12.,16.,20.,30.]:
    q=brentq(lambda x:sweep(x,u)-target,1e-5,4,xtol=1e-12)
    assert abs(sweep(q,u,1e-11)-target)<1e-8
    eff=q*F(u)
    lam=sqrt(u/(coef*g))
    s=sqrt(2*H/m)
    # Drift cost measured over one crossing time, including drift of u.
    cost=(3+eff)*s*max(1,sqrt(u/pi))*max(1,u)
    show('exponent q N lambda effective_q drift',u,q,coef*q/u if u else 0.,lam,eff,cost)
# Finite swept-band evolution with incoming adiabatic eigenvectors.
def solve(u,W):
    c=sqrt(u/pi)
    def rhs(y,s):
        a,b=s
        return 1j*y*a+c*b,c*a-1j*y*b
    z=c/(W+sqrt(W**2-c*c))
    v=1/sqrt(1-z*z)
    x=solve_ivp(rhs,[-W,W],(v+0j,1j*v*z),method='DOP853',rtol=2e-10,atol=1e-12)
    a,b=x.y[:,-1]
    # outgoing positive mode has b/a=-i z
    return abs(v*(b+1j*z*a))**2,abs(a)**2-abs(b)**2
for u in (.1,1.,4.):
    for W in (12.,24.,48.):
        p,r=solve(u,W)
        show('u W occupation rel_error norm',u,W,p,p/expm1(u)-1,r)
        if W==48:assert abs(p/expm1(u)-1)<1e-4 and abs(r-1)<1e-5
