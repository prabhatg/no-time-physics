from scipy.special import ellipe,ellipk,gamma
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np
from math import pi,sqrt,sin,exp,log
from functools import lru_cache
M=2.435e18;f=sqrt(.938272*M);m=.0755**2/f;g=75
sig=2.15e-6;crit=sqrt(.031/.969*2.1e-9)/sig
def normal(n):
    k=n+2;h=pi*sqrt(g/90)/M;T=(m*.15**n/(h*k))**(1/k)
    return T,m*f**2*k*h*T**2/(2*pi**2/45*g*T**3*4.4e-10)
def show(*args):print(*[x if isinstance(x,str) else '%.9g'%x for x in args],flush=True)
@lru_cache(None)
def run(p,n=4,X=800):
    # p=-ln(pi-theta)
    a=(n+3)/(n+2)
    T,c=normal(n)
    assert T*X**(-1/(n+2))>.15
    x=1e-5
    opts=dict(method='DOP853',rtol=1.e-10,atol=1e-13)
    if p>0:
        def rhs(t,y):
            q,v=y
            d=exp(min(q,2))
            return v,sin(d)/d-a*v/t-v*v
        def hit(t,y):return y[0]
        hit.terminal=True
        s=solve_ivp(rhs,(x,X),[-p,x/(a+1)],events=hit,**opts)
        assert s.success and s.t_events[0].size
        x=s.t[-1]
        y=pi-1,-s.y[1,-1]
    else:
        th=pi-exp(-p)
        y=th,-sin(th)*x/(a+1)
    def ode(t,y):return y[1],-sin(y[0])-a*y[1]/t
    grid=np.linspace(.8*X,X,2001)
    assert x<grid[0]
    s=solve_ivp(ode,(x,X),y,t_eval=grid,**opts)
    assert s.success
    th,v=s.y
    k=np.sin(th/2)**2+v*v/4
    J=8/pi*(ellipe(k)-(1-k)*ellipk(k))
    return c*np.trapezoid(grid**a*J,x=grid)/(.2*X),x,T*x**(-1/(n+2))
def slope(p):
    h=.0002*min(1.,(pi-exp(-p)))
    return (run(p+h)[0]-run(p-h)[0])/(2*h)*exp(p)
if __name__=='__main__':
    show('critical transfer',crit,'noise',sig)
    show('theta p fraction perRad isoFraction ratioToHarmonic')
    nu=1/12
    b=normal(4)[1]*4**nu*gamma(1+nu)**2/pi
    for th in (0.,.001,1.,pi-.1,pi-.01,pi-.001,pi-sig):
        p=-log(pi-th)
        r=run(p)[0]
        t=slope(p) if th else 0.
        show(th,p,r,t,(t*sig)**2/(2.1e-9+(t*sig)**2),r/(th**2*b) if th else '-')
        if th==.001:assert abs(r/(th**2*b)-1)<.0002
    p=brentq(lambda p:slope(p)-crit,4.,11.,xtol=1e-5)
    show('linear-screen-crossing',p,exp(-p),run(p)[0],slope(p))
    show('n T1 norm F(1) F(noise) p log10distance crossingX Tcross Ffine/F')
    for n in [4.,3.5,4.5]:
        p=brentq(lambda p:run(p,n)[0]-1,14.,580.,xtol=1e-6)
        r,x,T=run(p,n)
        check=run(p,n,1600)[0]/r
        show(n,*normal(n),run(-log(pi-1),n)[0],run(-log(sig),n)[0],p,-p/log(10),x,T,check)
        assert abs(check-1)<.005
