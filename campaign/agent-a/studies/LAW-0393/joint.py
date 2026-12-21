"""Integrated H I linewidth scores, k in 10^-50 GeV^3. No random sampling."""
from math import pi, log, sqrt
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import ndtri
from functools import lru_cache
pc,mp,sun=3.085677581e18,1.67262e-24,1.98847e33
n=.0012+2.8e5*sun/mp/(4*pi/3*(350*pc)**3)
conv=624.150907446*.938272*6.582119569e-25*1.e50/3
atoms=4.2e5*sun/mp
area=atoms/(2*pi*1.5e20)
var=area-(140*pc)**2/(8*log(2))
eff=atoms/(4*pi*var)**1.5
def say(s,*z):print(s,*['%.7g'%v for v in z])
def H(T,gal,Z=-1.5,xe=.01,scale=1.):
    if gal:
        return conv*eff*scale*(10**(Z-27.6)*T**.6+xe*7.5e-19*np.exp(-118348/T)/(1+np.sqrt(T/1.e5)))
    q=(7552/6000)**.6
    u=np.exp(118348*(1/7552-1/6000))
    return conv*1.e-30/n*((7-14.6*u)*(T/6000)**.6+(14.6-7*q)*np.exp(118348*(1/7552-1/T)))/(1-u*q)
def T(s):return 6100*(s/7.1)**2
def V(g):return (0,3,6) if g else (0,2,4)
def obs(g):return (9.1,.3) if g else (7.1,.4)
def cap(g,v,**kw):
    x,e=obs(g)
    return H(T(sqrt((x+ndtri(.975)*e)**2-v*v)),g,**kw)
@lru_cache(maxsize=5)
def marginal(g,vs,steps,**kw):
    x,e=obs(g)
    t=np.linspace(0,12,steps+1)
    power=np.r_[0.,H(T(t[1:]),g,**kw)]
    window=2*H(6000,g,**kw)
    assert power[-1]>100+window and np.all(np.diff(power)>0)
    s=sum(np.exp(-.5*((np.sqrt(t*t+v*v)-x)/e)**2) for v in vs)/len(vs)
    # Integrate directly in heating coordinates at nonuniform thermal knots
    cum=cumulative_trapezoid(s,power,initial=0.)
    def G(k):return np.interp(k,power,cum)
    return lambda k:(G(k+window)-G(k))/window
def score(name,f=1.,g=1.,K=100.,va=V(0),vb=V(1),steps=240000,**kw):
    X=np.linspace(0,K,steps+1)
    a=marginal(0,va,steps)(f*X)
    b=marginal(1,vb,steps,**kw)(g*X)
    ll=a*b
    cum=cumulative_trapezoid(ll,X,initial=0.)
    z=cum[-1]/K
    q=np.interp(.95*cum[-1],cum,X)
    capAB=min(cap(0,min(va))/f if f else np.inf,cap(1,min(vb),**kw)/g if g else np.inf)
    say(name,ll[0],z,ll[0]/z,q,capAB)
    return z,ll[0],q
if __name__=="__main__":
    sg=sqrt(var+(140*pc*64/35)**2/(8*log(2)))
    N=atoms/(2*pi*sg**2)
    say('LGS radius, n0, n_eff, 64 arcsec sigma,Npeak,diameter pc',sqrt(var)/pc,eff*sqrt(8),eff,sg/pc,N,2*sg*sqrt(2*log(N/5e18))/pc)
    for g in [0,1]:
        say('k0 and Bonferroni ceilings',H(6000,g),*[cap(g,v) for v in V(g)])
    for v in [0,3,6,7.2]:
        t=T(sqrt(9.1**2-v*v))
        say('v T Lya fraction C/C0 tcool Gyr',v,t,1-H(t,1,xe=0)/H(t,1),H(t,1)/H(6000,1),1.5*1.380649e-16*t*conv/H(t,1)/3.15576e16)
    print('test Z0 Z1 BF01 q95 Bonferroni')
    z0=score('coarse',steps=120000)
    z=score('joint')
    assert max(abs(np.array(z0)/np.array(z)-1))<1.e-5
    score('narrow',K=.1)
    for f,g in [(.1,.1),(.01,.01),(0,0),(.1,1),(1,.1),(0,1),(1,0)]:
        score('f='+str((f,g)),f,g)
    vals=[]
    for y in V(1):
        vals.append(score('LGSv'+str(y),vb=(y,)))
        for x in V(0):score('v='+str((x,y)),va=(x,),vb=(y,))
    say('LGS bulk weights H1',*[t[0]/(3*z[0]) for t in vals])
    say('LGS bulk weights H0',*[t[1]/(3*z[1]) for t in vals])
    for title,params in [('extra width',dict(vb=(7.2,))),('enlarged',dict(vb=(0,3,6,7.2))),
            ('D620',dict(scale=810/620)),('Z-2',dict(Z=-2)),('Z-1',dict(Z=-1)),
            ('xe.001',dict(xe=.001)),('xe.1',dict(xe=.1)),('no beam',dict(scale=(var/area)**1.5))]:
        score(title,**params)
