"""Independent optical tick and incidence readers in a flat spatial FLRW patch."""
import numpy as np
from scipy.special import roots_legendre
from math import log, sqrt, exp, cosh, sinh
rng=np.random.default_rng(364117)
M=4096
def flat(t): return 0*t+1
def radiation(t): return 1+t
def distorted(t): return 1+t+8*(t*(1-t))**2*(2*t-1)
def quad(f,l=0.,r=1.):
    x,w=roots_legendre(18)
    d=np.asarray(r)-l
    t=np.asarray(l)[...,None]+np.asarray(d)[...,None]*(1+x)/2
    return d*(f(t)@w)/2
def intervals(n):
    a=np.arange(n)/n
    return a,a+1/n
def A4(a,n):
    l,r=intervals(n)
    t=(l+r)/2
    return n**4*32*(quad(lambda x:(x-l[:,None])**3*a(x)**4,l,t)+
        quad(lambda x:(r[:,None]-x)**3*a(x)**4,t,r))
def reference(a):
    tau=quad(a)
    return np.array([a(0)*a(1)/sqrt(quad(lambda t:6*t*(1-t)*a(t)**4)),
                     tau/a(0),quad(a,0,.5)/(2*tau)])
def estimates(c):
    n=c.shape[1]
    left,right=intervals(n)
    w=quad(lambda t:6*t*(1-t),left,right)
    root=c**.25
    first=(3*root[:,0]-root[:,1])/2
    last=(3*root[:,-1]-root[:,-2])/2
    valid=(c.min(axis=1)>0)&(first>0)&(last>0)
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.column_stack((first*last/np.sqrt(c@w),root.mean(axis=1)/first,
                 root[:,:n//2].sum(axis=1)/(2*root.sum(axis=1)))),valid
def run(a,n,N):
    base=A4(a,n)
    target=reference(a)
    mu=N*base/n**4
    truth=estimates(mu[None,:])[0][0]
    c=rng.poisson(mu,size=(M,n))
    y,valid=estimates(c)
    good=y[valid]
    err=good/target-1.
    # Independent oscillator at the supplied local scale, +/- .1% external error.
    phase=target[1]*(1+rng.uniform(-.001,.001,len(good)))
    hit=(abs(err).max(axis=1)<.01)&(abs(good[:,1]/phase-1)<.01)
    rms=100*np.sqrt(np.mean(err**2,axis=0)) if len(good) else [-1.]*3
    print(a.__name__,n,int(N),int(M-valid.sum()),hit.sum(),
        *(f'{v:.6f}' for v in [*rms,*truth]))
    if n==64 and N==1e12: assert hit.sum()>=.99*M
    if n==64 and N==1e6: assert hit.sum()<.1*M
def overlap(n,h,N):
    l,r=intervals(n)
    # Normalized slice volumes of rest and intersection for symmetric boosts.
    K=exp(-h/2)/2
    def both(t):
        y=abs(t-.5)
        z=np.maximum(K-y,0.)
        return 48*((.25-y*cosh(h/2)+y*y)*z-sinh(h/2)*z*z/2-z**3/3)
    def rest(t):return 32*(.5-abs(t-.5))**3
    def binned(g):
        b=np.minimum(np.maximum(.5-K,l),r)
        c=np.minimum(np.maximum(.5+K,l),r)
        return quad(g,b,c)
    p=binned(both)
    assert abs(sum(p)-exp(-h))<1e-12
    den=quad(lambda t:radiation(t)**4*rest(t),l,r)
    num=binned(lambda t:radiation(t)**4*both(t))
    weight=quad(rest,l,r)
    assert min(den-num)>-1e-13
    if h==0:num=den
    shared=rng.poisson(N*num,size=(M,n))
    other=rng.poisson(N*(den-num),size=(M,n))
    total=shared+other
    ok=(total.min(axis=1)>0)&(shared.sum(axis=1)>0)
    obs=-np.log((shared[ok]/total[ok])@weight)
    err=obs-h
    true=-log((num/den)@weight)
    passed=(abs(err)<.005).sum()
    rms=sqrt(np.mean(err**2)) if len(err) else -1.
    print(n,int(N),f'{h:.8f}',M-ok.sum(),passed,
        *(f'{e:.8f}' for e in [-log(num.sum()/den.sum()),true,rms]))
    if n==64 and N==1e12: assert passed>=.99*M
if __name__=='__main__':
    print('seed 364117 launches per cell',M)
    print('profile n N unresolved qualified rms_percent_H_time_radar deterministic_H_time_radar (-1 means no valid readings)')
    for a in (flat,radiation,distorted):
        print('target',a.__name__,*(f'{v:.9f}' for v in reference(a)))
        for n in (8,32,64):
            for N in (1e6,1e9,1e12):run(a,n,N)
    print('n N eta unresolved qualified naive_limit stratified_limit rms')
    for h in [0,log(2.),2]:
        for n in (8,32,64):
            for N in (1e6,1e9,1e12):overlap(n,h,N)
def budget(n,N):
    a=radiation
    base=A4(a,n)
    mu=N*base/n**4
    err=np.sqrt(3*np.log(200*n)/mu)
    assert max(err)<1
    lo,hi=mu*(1-err),mu*(1+err)
    left,right=intervals(n)
    w=quad(lambda t:6*t*(1-t),left,right)
    def edge(x,y):return (3*x**.25-y**.25)/2
    F1,F2=edge(lo[0],hi[1]),edge(hi[0],lo[1])
    L1,L2=edge(lo[-1],hi[-2]),edge(hi[-1],lo[-2])
    b,c=lo**.25,hi**.25
    print('joint 99 percent radiation count envelope',n,int(N),
      *(f'{x:.9f}' for x in [F1*L1/sqrt(hi@w),F2*L2/sqrt(lo@w),
                              b.mean()/F2,c.mean()/F1,
                              b[:n//2].sum()/(2*c.sum()),c[:n//2].sum()/(2*b.sum())]))
if __name__=='__main__':
    for n in [8,32,64]:budget(n,1e12)
    print('gain from 1 percent echo misassignment',-log(.99))
