"""Integrate the log-shift first. R is true minus measured pole mass."""
import numpy as np
from scipy.special import ndtr,log_ndtr,ndtri_exp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
data=np.load("locked.npz")
c,s,z=data["c"][:,0],data["s"][:,0],data["d"][:,2]
y,L,U=172.79,1.70,1.52
def kernel(r,m,Y,a):
    lo=m<Y
    w=np.where(lo,L,U)
    t=-np.abs(m-Y)/w
    lp=log_ndtr(t)+np.log(2*w/(L+U))
    g=ndtri_exp(lp)*np.where(lo,1,-1)
    u=(g-r*a)/np.sqrt(1-r*r)
    return (2/(L+U)/np.sqrt(2*np.pi*(1-r*r))*np.exp(.5*(g*g-u*u-t*t)),ndtr(-u))

def shifted(r,n):
    # Split the log prior at the change of width. Gaussian tails beyond 10 sigma.
    x,w=leggauss(n)
    mid=np.log(y/c[:,None])/.1
    res=np.zeros(2)
    for l,h in [(-10,mid),(mid,10)]:
        t=(h+l)/2+x*(h-l)/2
        weight=w*(h-l)/2*np.exp(-.5*t*t)/np.sqrt(2*np.pi)
        f=kernel(r,c[:,None]*np.exp(.1*t),y,z[:,None])
        res+=[(u*weight).sum()/len(c) for u in f]
    return res

def two(x):
    return 2*np.minimum(x,1-x)
print('overlap  Zc Zs Zfree  pc ps pfree  C/S C/free  lo hi powers +/-')
for r in (0.,-.5,.5):
    def cdf(v,m=c):return kernel(r,m,v,z)[1].mean()
    free=shifted(r,64)
    assert np.max(abs(free-shifted(r,88)))<1e-10
    Z,F=np.column_stack([np.mean(kernel(r,a,y,z),axis=1) for a in (c,s)]+[free])
    lower,upper=[brentq(lambda v:cdf(v)-p,120,240) for p in (.025,.975)]
    def power(m):return cdf(lower,m)+1-cdf(upper,m)
    out=[r,*Z,*two(F),*(Z[0]/Z[1:]),lower,upper,power(c*np.exp(.07)),power(c*np.exp(-.07))]
    print(*('%.8f'%x for x in out))
    if r==0:
        for j in [.5,1,2,3,5,7]:
            print('GeV up/down',j,'%.6f %.6f'%(power(c+j),power(c-j)))
