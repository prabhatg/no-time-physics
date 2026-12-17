from math import sqrt,pi,log,exp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import kn
from scipy.optimize import brentq
from functools import lru_cache
K=.65**4*(21+3*(.36/.65)**2+11*(.36/.65)**4)/(512*pi)
F=2.435e18
def eq(x):
    return 45*8*x*x*kn(2,x)/(4*pi**4*86.25)
@lru_cache(None)
def solve(m,r=1.,g=86.25,fine=False):
    s=2*pi*pi*g/45
    H=pi*sqrt(g/90)/F
    lam=s/H*K*r/m
    def fun(t,y):
        x=exp(t)
        return [lam/x*((eq(x)*86.25/g)**2*exp(-y[0])-exp(y[0]))]
    def event(t,y):return exp(y[0])-2*eq(exp(t))*86.25/g
    z=solve_ivp(fun,(log(14),log(500)),[log(eq(14)*86.25/g)],method='Radau',rtol=3e-9 if fine else 1e-8,atol=1e-12,events=event)
    assert z.success
    x=exp(z.t_events[0][0])
    Y=1/(exp(-z.y[0,-1])+lam/500)
    return 2.742e8*m*Y,x,2.742e8*m*x/lam,lam/5*eq(5)*86.25/g
print('K', '%.10g'%K)
for m in [700,900,1000,1050,1080,1100,1150,1200,1300,1500]:
    o,x,p,t=solve(m)
    lo=solve(m,1.2)[0];hi=solve(m,.8)[0]
    profile=max(0,lo-.120,.120-hi)/.001
    print(m,*['%.8g'%v for v in [o,x,p,t,lo,hi,-.5*profile**2]])
for r in [.8,1.,1.2]:
    for g in [80.,86.25,96.]:
        m=brentq(lambda m:solve(m,r,g)[0]-.12,700,1500)
        print('fit',r,g,'%.6f'%m)
        assert abs(solve(m,r,g,True)[0]-.120)<1.e-6
print('1100 rate factor to hit .120','%.7g'%brentq(lambda r:solve(1100,r)[0]-.120,.65,1.5))
