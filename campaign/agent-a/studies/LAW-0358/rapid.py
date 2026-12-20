"""Direct chord inversion. All densities refer to four-volume."""
from math import atanh,cosh,log,exp,ceil,pi
import numpy as np
from scipy.stats import poisson
from scipy.special import gammaln
from scipy.optimize import brentq

def probability(mu,l,u):
    return poisson.cdf(u,mu)-poisson.cdf(l-1,mu)

def solve(pct):
    # Use a shared denominator so breakpoint inclusion is exact.
    d=100**4
    a=(100-pct)**4
    b=(100+pct)**4
    A=a/d;B=b/d
    rate=lambda x: x*log(x)-x+1
    cutoff=log(40.)/min(rate(A),rate(B))
    # unit of breakpoint equals d/(a*b)
    n=ceil(cutoff*a*b/d)
    tags=np.unique(np.r_[np.arange(0,n+1,a,dtype=np.int64),
                         np.arange(0,n+1,b,dtype=np.int64),n])
    grid=tags.astype(float)*(d/(a*b))
    # A*mu=tags/b, B*mu=tags/a
    node=probability(grid,(tags+b-1)//b,tags//a)
    node[0]=0.  # Zero mean cannot define a relative reading
    # L,U inside each open interval
    l=tags[:-1]//b+1
    u=(tags[1:]-1)//a
    x,y=grid[:-1],grid[1:]
    pl=probability(x,l,u)
    pr=probability(y,l,u)
    peak=np.clip(np.exp((gammaln(u+1)-gammaln(l))/(u-l+1).clip(min=1)),x,y)
    pm=probability(peak,l,u)
    assert np.min(pm-np.maximum(pl,pr))> -1.e-10
    assert node[-1]>.95
    good=np.flatnonzero(pm>=.95)
    j=good[0]
    fn=lambda m: probability(m,l[j],u[j])-.95
    first=min(grid[np.flatnonzero(node>=.95)[0]],
              x[j] if pl[j]>=.95 else brentq(fn,x[j],peak[j]))
    # Last open interval with a failing subinterval to within rounding.
    j=np.flatnonzero(np.minimum(pl,pr)<.95)[-1]
    bound=y[j] if pr[j]<.95 else brentq(fn,x[j],peak[j])
    assert np.min(node[grid>=bound])>=.95
    assert np.min(pl[x>=bound])>=.95
    assert np.min(pr[x>=bound])>=.95
    assert bound<cutoff
    return np.array([first,bound,cutoff]),node[np.searchsorted(grid,bound)] if bound==y[j] else .95
print('relative percent first uniform Chernoff probability-at-uniform')
for pct in [15,5]:
    ans,v=solve(pct)
    print(pct,*('%.12g'%x for x in ans), '%.12g'%v)
    for eta in [0.,atanh(.9983),26.]:
        f=(cosh(eta)/.425)**4
        mu=2**20/f
        low=ceil(mu*(1-pct/100)**4)
        high=int(mu*(1+pct/100)**4)
        print('rapidity gamma mu-at-2^20 pass-at-2^20 uniform-host first-host',
              *('%.10g'%x for x in [eta,cosh(eta),mu,probability(mu,low,high),
                                     ans[1]*f,ans[0]*f]))
    print('uniform density times coordinate span^4 at rapidity 26',
          '%.10g'%(24*ans[1]/pi*cosh(26)**4))
