"""Exploratory serial transfer across private marked relay pairs. One shot per station."""
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import binomtest
n=64
M=2048
c=65536
rng=np.random.default_rng(365312)
v,w=roots_legendre(10)
u=(v+1)/2;w=w/2
for p in (0,1,2):
    x=np.arange(n+1)/n
    a=lambda y:(1+y)**p
    s=x[:-1,None]+u/n
    W=(6*s*(1-s)*a(s)**4)@w/n
    for r in (10**4,10**7):
        for margin in (.00005,.002):
            # each station armed in advance for a local two-bounce measurement
            start=x-2/n-margin
            T=np.tile(start,(M,1))
            samples=[]
            for j in range(2):
                t0=T.copy()
                for k in range(2):
                    A=1+T+.5/n
                    T=A*(1+(p+1)*rng.exponential(size=A.shape)/r/A**(p+1))**(1/(p+1))-1
                h=T-t0
                mean=np.zeros_like(h)
                for y in (u/2,1-u/2):
                    mean+=16*c*(n*h)**4*(a(t0[...,None]+h[...,None]*y)**4@(w*np.minimum(y,1-y)**3))
                samples.append(rng.poisson(mean))
            k,l=samples
            ok=(T<=x).all(1)&(k.min(1)>0)&(l.min(1)>0)
            rate=np.minimum(1,(c/2)/(1+np.maximum(0,2*l-k)))
            end=(3*(l/c)**.25-(k/c)**.25)/2
            F=end[:,0]*end[:,-1]
            ok&=F>0
            y=a(1)*np.sqrt(.5/(rate[:,:-1]@W))/np.where(ok,F,1)-1
            good=(ok&(abs(y)<.01)).sum()
            ci=binomtest(good,M).proportion_ci(.99)
            print('p r margin ready pass 99CI rms_ready',p,r,margin,ok.sum(),good,
                  '%.7f %.7f %.7f'%(ci.low,ci.high,(y[ok]@y[ok]/ok.sum())**.5 if ok.any() else -1))
