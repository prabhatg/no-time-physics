"""Disjoint probes, Poisson companions, no expansion powers accessible to reader."""
import numpy as np
from scipy.special import beta
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from math import exp
def infer(a,j,r):
    y=np.cbrt(a/np.maximum(1,r))
    q=j/np.maximum(1,a)
    lo=np.zeros_like(y);hi=lo+2
    for _ in range(48):
        s=(lo+hi)/2
        right=(2-s)**2*(4+s)/16>q
        lo,hi=np.where(right,s,lo),np.where(right,hi,s)
    valid=(j>0)&(a>j)&(a<r)
    return y*s,y*s/np.maximum(1e-10,1-y),valid
def audit(ds,T,d,k):
    # Simulator only. X uniform in reference cone, A,B nested in it.
    # Independent companions in this cone with mean M; accept iff none precedes X.
    w=3.**(ds-4)*beta(ds-3,4)
    w/=w.sum()
    M=2.**k
    def law(t):
        z=1-t
        r=max(0.,T-t)
        c=max(0.,r-d/2)**2*(r+d/4)
        rate=w@(t**(ds-4)/beta(ds-3,4))
        return rate*exp(-M*(w@t**ds))*np.array([c,r**3-c,z**3-r**3])
    t0=brentq(lambda t:M*(w@t**ds)-1,0,1)
    p,err=quad_vec(law,0,1,epsabs=1e-28,epsrel=1e-11,points=[t0,t0/2,2*t0,T-d/2,T])
    assert err<min(p)*1e-6
    j,a,r=np.cumsum(p/p.sum()*1e6)
    absd,rel,_=infer(a,j,r)
    print('host',ds[-1],'T',T,'log2 M',k,'accept %.5g bias abs %.6f gap %.6f'%(p.sum(),absd/d-1,rel*(1-T)/d-1))
    g=np.random.default_rng([390,int(ds[-1]),int(10*T),k])
    j,a,r=g.multinomial(100000,p/p.sum(),size=10000).cumsum(axis=1).T
    u,v,ok=infer(a,j,r)
    for label,e in [('absolute',u/d-1),('relative',v*(1-T)/d-1)]:
        print(label,'visible',ok.sum(),'hits',(ok&(abs(e)<.03)).sum(),'q10/50/90',*(f'{x:.5f}' for x in np.quantile(e[ok],[.1,.5,.9])))
for ds in [[12],[12,16]]:
    for T in [.5,.6]:
        for k in [32,48,64,88]:
            audit(np.array(ds),T,.8,k)
