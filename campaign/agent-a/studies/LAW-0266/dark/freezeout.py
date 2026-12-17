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
