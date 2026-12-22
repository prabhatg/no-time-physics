"""Author calculation in floating arithmetic. Exact independent certificates in math423.py."""
from math import sqrt,hypot
from scipy.optimize import brentq
from scipy.stats import binom
import numpy as np
n=24
def fmt(*xs):return ' '.join('%.11g'%v for v in xs)
def one(e):return .5+sqrt(e*(1-e))
def dual(lam,k=17):
    v=np.array([float(j>=k) for j in range(n+1)])
    choices=[]
    for t in range(n,0,-1):
        a,b=v[:-1],v[1:]
        d=b-a
        assert d.min()>=-1e-14
        r=np.hypot(lam,d)
        t=d/(lam+r)
        e=t*t/(1+t*t)
        choices.append((e,.5+t/(1+t*t)))
        v=(a+b+d*t)/2
    m=np.ones(1);cost=0.;peak=0
    for e,q in reversed(choices):
        cost+=m@e;peak=max(peak,max(e))
        m=np.r_[m*(1-q),0]+np.r_[0,m*q]
    assert abs(sum(m)-1)<1e-12 and abs(m[k:].sum()-v[0]-lam*cost)<1e-11
    return v[0],m[k:].sum(),cost/n,peak
def solve(e,k=17):
    lam=brentq(lambda l:dual(l,k)[2]-e,.000001,1.e5,xtol=1e-13)
    v,win,used,peak=dual(lam,k)
    primal=win*min(1,e/used) # mixing with zero-cost policy, ignoring any success there
    upper=v+n*lam*e
    assert abs(upper-primal)<1e-8
    return lam,peak,primal,upper
if __name__=='__main__':
    print('e k q binomial lambda peak primal_lower dual_upper')
    for e in [.0001,.001]:
        for k in [17,18,19]:
            print(fmt(e,k,one(e),binom.sf(k-1,n,one(e)),*solve(e,k)))
    for size in [.04,.05]:
        sol=brentq(lambda x:dual(x)[1]-size,.02,100)
        q=brentq(lambda x:binom.sf(16,24,x)-size,.5,.7)
        print('size e_adaptive q_cond e_cond',fmt(size,dual(sol)[2],q,(1-sqrt(1-4*(q-.5)**2))/2))
    # One distinct design parameter for a constant i.i.d. success probability.
    # Marginal likelihood under Beta(1,1) versus fixed q=.5 for an illustrative tally.
    for k in [17,18,19]:
        print('k power at .8, iid .8/.5 LR, uniform q/null BF, iid Fisher at .5',fmt(k,binom.sf(k-1,24,.8),
             1.6**k*.4**(n-k),1/(25*binom.pmf(k,24,.5)),24/.25))
