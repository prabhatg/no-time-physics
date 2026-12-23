"""Directly sample directions and thresholds, without drawing the analytic answer."""
import numpy as np
from math import exp,sqrt,log,pi
from scipy.stats import binom,hypergeom
rng=np.random.default_rng(43010)
def contrast(u):
    r=(u+1/u)/2
    t=(u-1/u)/2
    return r,t
def simulate(u,N,rho):
    r,t=contrast(u)
    ceiling=1+t+r
    groups=rng.poisson(ceiling*rho,size=N)
    idx=np.repeat(np.arange(N),groups)
    levels=rng.random(idx.size)*ceiling
    directions=rng.uniform(-1,1,idx.size)
    A=levels<=1
    B=levels<=1+t+r*directions
    neg=np.bincount(idx[A&~B],minlength=N)
    pos=np.bincount(idx[B&~A],minlength=N)
    return neg,pos
N=40000
for u in [1,2,4]:
    r,t=contrast(u)
    a,b=simulate(u,N,16)
    m=16*(r-t)**2/(4*r)
    assert abs(m-8/(u*(u*u+1)))<1e-12
    z=exp(-m)
    assert abs((a==0).mean()-z)<6*sqrt(z*(1-z)/N)
    assert abs(a.mean()-m)<6*sqrt(m/N)
    print('boost',u,'negative %.8f mean %.8f expected inclusion %.9f seen %d/%d ties %d'%(m,a.mean(),z,(a==0).sum(),N,((a==0)&(b==0)).sum()))
    print('rho for 1 percent error %.7f'%(16*log(100)/m))
def power(p,q,n):
    i=np.arange(n+1)
    m=i[:,None]+i[None,:]
    reject=hypergeom.sf(i[None,:]-1,2*n,m,n)<=.01
    return binom.pmf(i,n,p)@reject@binom.pmf(i,n,q)
for n in [12,20,30]:
    print('per arm',n,'one-sided Fisher power %.9f conservative %.9f'%(power(exp(-4),exp(-.8),n),power(.04,.42,n)))
# Robust fixed threshold for a single input with fixed rho.
k=binom.isf(.01,40,.04)+1
print('calibrated comparison n40 threshold %d size %.10f missed %.10g'%(k,binom.sf(k-1,40,.04),binom.cdf(k-1,40,.42)))
# Order-sensitive local probe vs an assumption of no order memory.
k=binom.isf(.01,40,.50)+1
print('probe n40 threshold %d size %.10f power at .90 %.10f'%(k,binom.sf(k-1,40,.5),binom.sf(k-1,40,.9)))
# Check angular averages for submaximal gradients.
from scipy.integrate import quad
for u in (1,2,4):
    r,t=contrast(u)
    for h in [0,.3,.6,.9,1]:
        avg=quad(lambda w:max(0,r*h*w-t),-1,1,epsabs=1e-11)[0]/2
        val=(r*h-t)**2/(4*r*h) if r*h>t else 0
        assert abs(avg-val)<1e-9 and val<=(r-t)**2/(4*r)+1e-12
print('15 angular checks')
