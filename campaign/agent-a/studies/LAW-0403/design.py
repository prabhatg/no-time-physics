"""Design-only lock, no external data. Relative normalization at z=0 held fixed."""
from math import exp,expm1,log,sqrt,pi,ceil,hypot
from scipy.integrate import quad
from scipy.stats import norm
from scipy.optimize import brentq
from scipy.special import roots_hermitenorm
import numpy as np

Om=.315
A=299792458*67400/3.085677581491367e22
print("accelerations 1e-10 SI: A_Lambda, lock, Hubble at z0, Verlinde H0/6",
      *("%.8f"%(v*1e10) for v in [A*sqrt(1-Om),A*sqrt(1-Om)/(2*pi),A/(2*pi),A/6]))
def change(y,delta):
    return .5*log(expm1(-sqrt(y))/expm1(-sqrt(y)*exp(-.5*delta)))
c=norm.isf(.025)
def power(d):
    return norm.sf(c-d)+norm.cdf(-c-d)
need=brentq(lambda d:power(d)-.9,1,6)
def summarize(y,delta,s):
    # Zf integrates a log-scale offset, not a Gaussian speed approximation
    m=change(y,delta)
    def both(d):
        z0=norm.pdf(d/s)/s
        zH=norm.pdf((d-m)/s)/s
        zf=quad(lambda t:exp(-.5*(t*t+((d-change(y,.50*t))/s)**2))/(2*pi*s),-12,12,
                epsabs=1e-13,epsrel=1e-12,points=[0,delta/.5])[0]
        r,w=roots_hermitenorm(256)
        check=sum(wi*exp(-.5*((d-change(y,.50*ti))/s)**2) for ti,wi in zip(r,w))/(2*pi*s)
        assert abs(zf-check)<1e-9
        return z0/zH,z0/zf,zH/zf
    return m,expm1(m),power(m/s),m/need,*both(0),*both(m)
print("z y SE Hratio dlnv fracV power SE90  C/H C/F H/F at C then at H")
for z in [.1,.5,1.,2.]:
    E=sqrt(1+Om*((1+z)**3-1))
    for y in [.01,.1,1,10]:
        for s in [.05,.10]:
            print(*("%.7g"%v for v in [z,y,s,E,*summarize(y,log(E),s)]))
print("pairs design .15 independent .03 floor y=.1, maxSE, n90, achieved, floored limit")
for z in [.1,.5,1.,2.]:
    E=sqrt(1+Om*((1+z)**3-1))
    m=change(.1,log(E))
    maxs=m/need
    n=ceil(.15**2/(maxs**2-.03**2)) if maxs>.03 else None
    print(z,"%.6f"%maxs,n,"%.6f"%power(m/hypot(.03,.15/sqrt(n))) if n else "unreachable",
          "%.6f"%power(m/.03))
print("D90 %.8f"%need)
