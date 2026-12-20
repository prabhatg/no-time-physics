"""Two transverse vacuum polarizations. No coordinates enter decode()."""
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from scipy.stats import binomtest
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

I=np.eye(2)
O=np.zeros_like(I)
init=np.vstack([I,O])
offsets=.24*np.array([[1.,0.],[0.,1.],[2**-.5,2**-.5]])
plus=np.diag([.56,-.56])
cross=np.array([[0.,.36],[.36,0.]])
def step(e,h,t):
    return expm(t*np.block([[O,I],[h,O]]))@e
mid=step(init,plus,.5)
end=step(mid,cross,.5)
@lru_cache(None)
def state(u,mode):
    if mode=='flat':return init
    if mode=='reverse':
        return np.vstack([end[:2]+(3-u)*end[2:],-end[2:]])
    if u<=0:return init
    if u<.5:return step(init,plus,u)
    if u<1:return step(mid,cross,u-.5)
    return np.vstack([end[:2]+(u-1)*end[2:],end[2:]])
def area(u,mode):
    e=state(u,mode)[:2]
    return e.T@e
def projected(h):
    return np.sum((offsets@h)*offsets,axis=1)
@lru_cache(None)
def nodes(n):
    return leggauss(n)
def avg(u,t,mode,n):
    # W/t by direct numerical integration of the inverse transverse metric.
    x,w=nodes(n)
    cuts=[u]+[a for a in (0,.5,1) if u<a<u+t]+[u+t]
    z=np.zeros_like(I)
    for a,b in zip(cuts,cuts[1:]):
        s=(a+b+(b-a)*x)/2
        inv=np.linalg.inv(np.array([area(k,mode) for k in s]))
        z+=(b-a)/(2*t)*np.einsum("i,ijk->jk",w,inv)
    return np.linalg.inv(z)
def model(u,mode,n):
    out=[]
    for off,t in [(0,1.2),(0,.6),(-.3,.6)]:
        h=avg(u+off-t/2,t,mode,n)
        if u==2:
            ea=state(u+off-t/2,mode)[:2]
            eb=state(u+off+t/2,mode)[:2]
            assert np.max(np.abs(h-ea.T@eb))<1e-10
        z=projected(h)/t**2
        assert min(z)>0 and max(z)<1
        out.append(np.r_[1,(1-z)**2])
    return np.array(out)
def echo(mode):
    # Solve two independent null boundary problems using the integral.
    out=[]
    for ray in offsets:
        start=2.
        for _ in range(2):
            delay=brentq(lambda t:t*t-ray@avg(start,t,mode,24)@ray,.01,.51)
            start+=delay
        out.append(start-2.)
    return np.array(out)
def decode(count):
    # Spatial and echo estimates from supplied spans and count data.
    with np.errstate(invalid='ignore',divide='ignore'):
        ratio=count[...,1:]/count[...,:1]
        z=np.array([1.2,.6,.6])[:,None]**2*(1-np.sqrt(ratio))
        big,small,early=[z[...,i,:] for i in range(3)]
        a=(4*small-big)/3
        c=(small-big)/.27
        b=(a-early)/.3
        t1=b/4+np.sqrt(a+(b/4)**2)
        j=a+t1*(b+c*t1)
        g=b+2*t1*c
        t2=g/4+np.sqrt(j+(g/4)**2)
        valid=(np.all(count>0,axis=(-2,-1)) & np.all(z>0,axis=(-2,-1)))
        length=np.where(valid[...,None],np.sqrt(a),np.nan)
        duration=np.where(valid[...,None] & (a>0) & (j>0),t1+t2,np.nan)
    return length,duration
def show(z):return ' '.join('%.9f'%v for v in z)
for m in ['flat','wave','reverse']:
    # Upper bound ||E'|| <= sqrt(.56) sinh(sqrt(.56)) for all segments
    # through u=3.02, since the tidal profile is supported on [0,1].
    us=np.linspace(1.4,3.02,163) if m=='reverse' else np.linspace(-.1,3.02,313)
    sv=min(np.linalg.svd(state(t,m)[:2],compute_uv=False)[1] for t in us)
    assert sv>.01 and np.sqrt(.56)*np.sinh(np.sqrt(.56))<1
    print(m,'sample singular minimum %.8f'%sv)
    a=model(2,m,24)
    assert np.max(abs(a-model(2,m,48)))<1e-10
    true_l=np.sqrt(projected(area(2,m)))
    true_t=echo(m)
    l,t=decode(a)
    print('length',show(true_l),'echo',show(true_t))
    print('one long length errors',show(1.2*np.sqrt(1-np.sqrt(a[0,1:]))/true_l-1))
    print('nested analytic transfer errors',show(l/true_l-1),show(t/true_t-1))
    assert np.max(abs(l-true_l))<1e-9 and np.max(abs(t-true_t))<1e-9
assert np.max(abs(model(2,'wave',24)[:2]-model(2,'reverse',24)[:2]))<1e-10
print('reversal echo fractional change',show(echo('reverse')/echo('wave')-1))
b=model(.5,'wave',24)
assert np.max(abs(b-model(.5,'wave',48)))<1e-10
print('during wave length errors',show(decode(b)[0]/np.sqrt(projected(area(.5,'wave')))-1))
def passes(a,b):
    count=int(np.sum(np.all(np.abs(a/b-1)<=.01,axis=-1)))
    ci=binomtest(count,2048).proportion_ci(.99)
    return '%d [%.5f,%.5f]'%(count,ci.low,ci.high)
rng=np.random.default_rng(369521)
for N in [10**5,10**7]:
    for m,allgain,central in [('flat',1,1),('wave',1,1),('wave',.8,1),('wave',1,1.01)]:
        means=model(2,m,24)*N*allgain*np.array([[16],[1],[1]])
        means[:,0]*=central
        data=np.stack([rng.poisson(mu,(2048,4)) for mu in means],axis=1)
        ref=echo(m)
        ticks=rng.poisson(N*ref,(2048,3))/N
        y,t=decode(data)
        spatial=np.sqrt(projected(area(2,m)))
        print(N,m,allgain,central,'invalid',np.sum(~np.isfinite(t).all(axis=-1)))
        print('ruler',passes(y,spatial),'tick',passes(ticks,ref),'transfer',passes(t,ticks))

# Exploratory after the holdout. Add the late .6 window as a calibration channel.
def corrected(x):
    with np.errstate(invalid='ignore',divide='ignore'):
        z=np.array([1.2,.6,.6,.6])[:,None]**2*(1-np.sqrt(x[...,1:]/x[...,:1]))
        big,small,before,after=[z[...,i,:] for i in range(4)]
        a=(4*small-big)/3
        lam=1-np.mean(after+before-2*a,axis=-1)/.72
        calibrated=x[...,:3,:].astype(float)
        calibrated[...,0]*=lam[...,None]**2
        return lam,decode(calibrated)
rng=np.random.default_rng(369522)
m='wave'
h=avg(2,.6,m,48)
late=np.r_[1,(1-projected(h)/.6**2)**2]
a=np.vstack([model(2,m,24),late])
for central in [1.,1.01]:
    means=a*10**7*np.array([[16],[1],[1],[1]])
    means[:,0]*=central
    lab,(l,t)=corrected(means)
    assert abs(lab-central**(-.5))<1e-10 and max(abs(t-echo(m)))<1e-9
    data=np.stack([rng.poisson(mu,(2048,4)) for mu in means],axis=1)
    ticks=rng.poisson(10**7*echo(m),(2048,3))/10**7
    lam,(l,t)=corrected(data)
    print('extra late',central,'gain median %.7f'%np.median(lam**(-2)),'ruler',passes(l,np.sqrt(projected(area(2,m)))),'tick',passes(ticks,echo(m)),'transfer',passes(t,ticks))
