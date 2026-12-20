import numpy as np
from scipy.stats import qmc
from scipy.special import eval_genlaguerre,pdtr
from math import pi
from trials import target,fmt
rng=np.random.default_rng(344011)
def quant(u,v):
    lo=-np.ones(len(u),dtype=int);hi=lo+33
    while np.any(pdtr(hi,v)<u):hi*=2
    while (hi-lo).max()>1:
        m=(hi+lo)//2
        good=pdtr(m,v)>=u
        hi[good]=m[good];lo[~good]=m[~good]
    return hi
def draw():
    g=[]
    for j in (1,2,3):
        a,b,r,u,v=qmc.Sobol(5,seed=int(rng.integers(2**31))).random_base2(13).T
        t=.25*j+.1*(a-b);u=2*u-1
        mu=16*t*t*(1-r*r)
        mark=np.stack([rng.poisson(mu),quant(v,mu)])
        y=eval_genlaguerre(mark,1,9/64)/(1+mark)
        g.append([[np.mean(t*np.cos(p*t*u)-z*4.5*t**3*r*r*np.cos(p*t*r*u)) for z in [0,*y]] for p in np.pi*np.arange(1,4)])
    return g
A=np.array([draw() for _ in range(64)])
np.savetxt('strata.dat',A.reshape(64,-1),fmt='%.11g')
for k in range(3):
    for c in range(3):
        ref,amp=target(pi*(k+1),3*int(c>0))
        B,H,I=A[:,:,k,c].T
        C=H/(2*B);ok=(B>0)&(abs(C)<1)
        e=np.full((3,64),np.inf)
        z=(4*C**2-1)*B
        e[0,ok]=abs(B[ok]/np.sqrt(1-C[ok]**2)/amp-1)
        e[1,ok]=abs(z[ok]-I[ok])/amp
        e[2,ok]=abs(z[ok]-ref[2])/amp
        err=np.median(e,axis=1)
        print('p/pi control valid X third exactThird p95X pass',k+1,c,fmt([ok.mean(),*err,np.quantile(e[0],.95)]),ok.mean()>=.95 and err.max()<.01)
