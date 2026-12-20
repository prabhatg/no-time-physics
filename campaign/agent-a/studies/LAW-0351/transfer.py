"""Exploratory tests. Ranging in the original two tagged geometries with K supplied."""
from math import log1p,sqrt,asin,expm1,log
from scipy.optimize import brentq
from scipy.stats import norm
from numpy.random import default_rng
from dimension import K
from gravity import cap
def radius(A,B,C,k):
    def V(x):return 2*(-log1p(-k*x)-k*x)/k**2
    x,y=(brentq(lambda x:V(x)-v,0,.95/k) for v in (A,B))
    def area(l):
        return V(l)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-k*l))
    t=brentq(lambda l:area(l)-C,0,min(x,y))
    q=(x-t)*(y-t)/(t*(1-k*x)*(1-k*y))
    return asin(sqrt(k*q))/sqrt(k) if k*q<1 else 0
def range_test():
    rng=default_rng(35191);A=.01;B=5.76;C=.0078073320020915395
    print('branch n missing pass15 pass2 RMSvalid')
    for j,k in enumerate(K):
        actual=radius(A,B,C,k)
        for i in [10,14,18,22,26,30]:
            n=2**i
            inside=rng.binomial(n,C/B,1024)
            outside=rng.poisson(n*(A-C)/B,1024)
            q=[radius((a+b)*B/n,B,a*B/n,k)/actual for a,b in zip(inside,outside) if a*b>0]
            e=[abs(v-1) for v in q if v]
            print(j,n,1024-len(e),sum(v<.15 for v in e),sum(v<.02 for v in e),'%.7g'%sqrt(sum(v*v for v in e)/len(e)))
def sensitivities():
    print('eps shift in proper density at a=.5, fixed-Einstein-density ratio, conditional total for 2-sided 95%, 90% power')
    for e in [0,1e-6,cap,.01]:
        s=e/(1-e)
        d=expm1(-4*s*log(2))
        print('%.10g %.10g %.10g'%(e,d,d+1), 'inf' if not d else '%.7g'%(((norm.ppf(.975)+norm.ppf(.9))*(2+d)/d)**2))
    print('static calibration critical pair ratio %.10f'%((28+sqrt(28**2-4*11**2))/22))
if __name__=='__main__':range_test();sensitivities()
