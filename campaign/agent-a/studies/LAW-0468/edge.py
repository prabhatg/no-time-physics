"""Test the lifetime limit near the soft endpoint."""
from bounce import *
from math import log
mu=.93956542194/2.4
v=131.7/(2*sqrt(12))
rho=v/mu
year=365.25*86400
hbar=6.582119569e-25
age=13.8e9
limit=log(age*year*mu/hbar)
def clock(q,B,D):
    X=B*rho**2
    out(q,'action exponent log10 years critical ratios and thermal crossover in GeV',B,X,(X-log(year*mu/hbar))/log(10),
        *[sqrt((limit+log(z))/B) for z in [1.e-12,1.,1.e12]],D*v**2/(mu*limit))
if __name__=='__main__':
    out('mu v ratio log limit',mu,v,rho,limit)
    for q,B in [(3000,82.41394828),(10000,6.770000576)]:
        clock(q,B,state(q,'C',.05,32)[4]-state(q,'A',.05,32)[4])
    for q in [14400,14500]:
        for h,L,n,T in [(.25,30,65,9),(.16,32,92,10),(.1,34,106,10)]:
            b=Bounce(q,h,L,n,T)
            y=b.solve(b.seed())
            assert charge_error(b,y)<1e-7
            out('h s0',h,y[len(b.r)]/h)
            clock(q,b.action(y),state(q,'C',h,L)[4]-state(q,'A',h,L)[4])
            if h==.25:out('index even odd',index(b,y,0),index(b,y,0,True))
