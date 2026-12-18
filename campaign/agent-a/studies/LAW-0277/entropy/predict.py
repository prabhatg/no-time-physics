"""Predict before distances. Distances use this same density."""
import numpy as np
from scipy.special import betainc,betaincinv,roots_legendre
from scipy.optimize import brentq,minimize_scalar
R=1/3400; b=3/52
edge=np.log(2)/2
def F(u):
    return betainc(1/3,1/3,np.minimum(-np.expm1(-2*u),np.exp(-2*u)))**3
def basis(n):
    x,w=roots_legendre(n)
    u=np.r_[edge*(x+1)/2,edge+(25-edge)*(x+1)/2]
    a=np.r_[w*edge/2,w*(25-edge)/2]*F(u)
    return u,a/a.sum()
u,w=basis(320)
def Lof(o):return (1+R)*o/(1-o)
def cdf(o,tau):
    y=u/(tau*b*np.sqrt(Lof(o)))
    return w@((1+y)*np.exp(-y))
def density(o,tau,u=u,w=w):
    y=u[:,None]/(tau*b*np.sqrt(Lof(o)))
    return (w@(y**2*np.exp(-y)))/(2*o*(1-o))
def quant(tau,p):return brentq(lambda o:cdf(o,tau)-p,1e-9,1-1e-12,xtol=1.e-14)
cases={'central':1.5,'early':1.,'late':1.75,'electron.8':1.5/.8**2,'electron1.2':1.5/1.2**2,
       'proton10':1/(1/1.5+.1),'proton100':1/(1/1.5+.01)}
def peak(tau):
    k=b*np.sqrt(Lof(.7))
    return minimize_scalar(lambda t:-t*t*np.exp(-t/tau)*F(k*t),bounds=(0,30),method='bounded',options={'xatol':1e-11}).x
if __name__=='__main__':
    print('case tau q16 q50 q84 window peak(Gyr) L50')
    for name,t in cases.items():
        q=[quant(t,p) for p in [.16,.5,.84]]
        print(name,*['%.7f'%x for x in [t,*q,cdf(.75,t)-cdf(.65,t),peak(t),Lof(q[1])]])
    print('edge at .70',round(edge/(b*np.sqrt(Lof(.7))),6))
    # weighting stars later than t0 differently has gamma(2) survival
    for r in [.5,2]:
        def tail(y): return (1+y)*np.exp(-y)
        def delayed(o):
            y=u/(b*1.5*np.sqrt(Lof(o)))
            y0=5/1.5
            return (w@(tail(y)+(r-1)*tail(np.maximum(y,y0))))/(1+(r-1)*tail(y0))
        print('late dust',r,'median/window',round(brentq(lambda o:delayed(o)-.5,.01,.99999),6),round(delayed(.75)-delayed(.65),6))
