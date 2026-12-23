"""Conditional flux comparison and scale reach. Parameters cited in tests.md."""
import numpy as np
from math import pi,log,sqrt
from scipy.stats import norm
def ratio(e):
    x=e*e
    return 1/6+5*x*(1+x/4)/(576*(1+73*x/24+37*x*x/96))
def integrate(e,N):
    E=np.arange(N)*2*pi/N
    r=1-e*np.cos(E)
    x=np.array([np.cos(E)-e,sqrt(1-e**2)*np.sin(E)])
    v=np.array([-np.sin(E),sqrt(1-e**2)*np.cos(E)])/r
    a=-x/r**3
    j=-v/r**3+3*x*(x*v).sum(axis=0)/r**5
    H=j[:,None]*x[None,:]+3*a[:,None]*v[None,:]
    T=H+H.swapaxes(0,1)
    s=np.sum(T**2,axis=(0,1))
    t=(T[0,0]+T[1,1])**2
    return np.mean(r*(2*s+t))/60/(np.mean(r*(s-t/3))/5)
for e in (0,.087777023,.617133,.9):
    z=ratio(e)
    print('orbit',e,'closed and quadrature',z,integrate(e,512),integrate(e,4096))
    assert all(abs(integrate(e,n)-z)<1e-11 for n in (512,4096))
for name,e,y,s in [('J0737',.087777023,.999963,.000063),('B1913',.617133,.9983,.0016)]:
    R=ratio(e)
    Z=(R-y)/s
    print(name,'z logBF f95 Fisher',Z,((1-y)**2-(R-y)**2)/(2*s*s),
          (1-y+norm.ppf(.95)*s)/(1-R),((1-R)/s)**2)
    assert Z < -5
a=sqrt(4*log(3))*1.616255e-35
c=299792458
hc=1.973269804e-16 # GeV m, hbar c
E=hc/a*sqrt(12/(1-1/6))
print('grain m, step s, minimum E2 GeV',a,a/(c*sqrt(6)),E)
print('axis force 52um, optical phase axis vs body diagonal, GW 100Hz group',
      .75*(a/52e-6)**2, (2*pi*a/1e-6)**2/36,(5/48)*(2*pi*100*a/c)**2)
for limit in (1.3e11,6e-8*1.22089e19,1e13):
    u=(limit/E)**2
    print('limit, relative coefficient, proxy logBF, log-grain Fisher',limit,u,-.5*(norm.ppf(.95)*u)**2,4*(norm.ppf(.95)*u)**2)
print('bench size power',norm.sf(3.2),norm.cdf(3.2))
