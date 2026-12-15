from math import pi,factorial
import numpy as np
from scipy.signal import fftconvolve
from scipy.stats import poisson
def law(L):
    D=4*np.sin(np.arange(L)*pi/L)**2
    d=D[:,None,None]+D[None,:,None]
    t=(D[None,None,:]+d)/16
    h=np.sqrt(t*(1-t))
    mu=np.divide(d,2*h*L**3,out=np.zeros_like(h),where=h>0)
    return mu,h,2*np.arcsin(np.sqrt(t))
def cdf(mu,x,B,m,up):
    k=np.ceil(x*m+1e-10) if up else np.maximum(0,np.floor(x*m-1e-10))
    ps=np.bincount(k.ravel().astype(int),weights=mu.ravel()/mu.sum())
    probs=poisson.pmf(np.arange(38),mu.sum())
    y=np.array([1.])
    sums=np.zeros(len(B))
    for i,p in enumerate(probs):
        v=y.cumsum()
        sums+=p*v[np.minimum(B*m,len(y)-1)]
        y=fftconvolve(y,ps)[:B.max()*m+1]
        assert y.min()>-1e-12
    assert poisson.sf(len(probs)-1,mu.sum())<1e-18
    return sums
B=np.array([2,4,8])
for L in (8,16,32):
    mu,h,w=law(L)
    assert abs((mu*h).sum()-2)<1e-11
    print('L',L,'mu %.10f survival %.10f'%(mu.sum(),np.exp(-mu.sum())))
    for key,x in [('H',h),('log',w)]:
        print(key,'mean %.9f variance %.9f'%((mu*x).sum(),(mu*x*x).sum()))
        if L!=8:continue
        for m in [128,1024]:
            lo=1-cdf(mu,x,B,m,False)-1e-12
            hi=1-cdf(mu,x,B,m,True)+1e-12
            for j,b in enumerate(B):
                print('B',b,'bins',m,'tail %.10f %.10f'%(lo[j],hi[j]))
            if m==1024:assert np.max(hi-lo)<.03
