"""Direct-cone de Sitter echoes and shrinking FLRW stencil."""
import numpy as np
from math import pi,cos,sqrt,atanh
from scipy.integrate import quad
from scipy.optimize import brentq
def fmt(*v):return ' '.join('%.8g'%x for x in v)
H,ell,hc=6e9,7.5e-25,1.973269804e-16
print('mGeV Hlength_m H_ell',fmt(sqrt(6)*hc/ell,hc/H,H*ell/hc))
def integ(f,x=0,y=1):return quad(f,x,y,epsabs=1e-12,epsrel=1e-12)[0]
def cone(a,d):
    return np.array([2*d*d*integ(lambda x:(1-x)*a((k+x)*d)**3)/a((k+1)*d) for k in (-2,0,2)])
def W(x,b):return 1+.3*(cos(2*pi*x)-3/pi**2)+b*(cos(4*pi*x)-3/(4*pi**2))
b=brentq(lambda y:integ(lambda x:W(x,y)**.75)-W(0,y)**.25,-.4684,-.4682)
def old(x):return W(x/.1,b)**.25
def ds(x):return 1/(1-x)
def flat(x):return 1.
def model(v):
    m,l,p=v.T
    q=(p-m)/np.where(p+m>0,2*(p+m),1.)
    return (2*l*np.arctanh(q)/np.where(q!=0,q,1.)+2*l*(q==0),l,(q/np.where(l>0,l,1.))**2*(l>0),
            (p-2*l+m)/np.where(l>0,8*l**3,1.)*(l>0))
oldR=-(.3+4*b)*(2*pi/.1)**2/(8*W(0,b)**1.5)
print('old R/(12H^2)',fmt(oldR))
for a,r in [(old,oldR),(ds,1)]:
    for k in [0,1,2,3,5,7,9,11]:
        v=cone(a,.1/2**k)**.5
        print(a.__name__,'halvings dsR stencilR relative_bias',k,fmt(*model(v)[2:],model(v)[3]/r-1))
rng=np.random.default_rng(345851)
for a,d,r in [(ds,.02,1),(ds,.1,1),(ds,.25,1),(flat,.1,0),(old,.1,oldR)]:
    truth=[integ(a,-d,d),d*a(0),r,r]
    mu=cone(a,d)
    if a==ds:
        assert abs(truth[0]-2*atanh(d))<1e-12
        assert np.max(abs(mu**.5-d/(1-d*np.array([-2,0,2]))))<1e-12
    else:assert np.max(abs(mu-.01))<1e-12
    for gain in [1,10**6]:
        scale=204800*gain
        z=rng.poisson(scale*mu,size=(8192,3))
        print(a.__name__,d,gain,'truthD L R means empty',fmt(*truth[:3],*(scale*mu)),np.sum(z.min(axis=1)==0))
        for tag,x,t in zip(('D','L','dSR','stencilR'),model(np.sqrt(z/scale)),truth):
            e=(x-t)/(t if t else 1)
            rms=np.mean(e*e)**.5
            ci=1.96*np.std(e**2,ddof=1)/(2*rms*np.sqrt(len(e)))
            print(tag,'RMS ci95 q025 q50 q975 failures',fmt(rms,ci,*np.quantile(e,[.025,.5,.975])),np.sum(abs(e)>(.05 if tag in ['L','D'] else .1)))
