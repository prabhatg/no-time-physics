"""Author solution. Geometric retry, finite timeout and a two-test extension."""
from campaign import fmt
from math import sqrt,hypot,log2
from scipy.stats import binom,nbinom
from scipy.optimize import brentq
import numpy as np
n,k=24,17
def state(p,two=False):
    v=[float(j>=k) for j in range(n+1)]
    for m in range(n,0,-1):
        row=[]
        for a,b in zip(v,v[1:]):
            A=(a+b)/2;D=b-a
            assert D>=-1e-14
            if two:
                W=min(b,(A+hypot(A,sqrt(4.5*p/(1-p))*D))/2)
            else:
                W=((1+p)*A+hypot((1-p)*A,sqrt(p)*D))/2
                t=p*D/(2*(W-p*A)) if W>0 else 0
                assert abs(W-(A*(1+t*t)+D*t)/(1+t*t/p))<4e-15
            row.append(W)
        v=row
    return v[0]
def capped(p,cap=6000):
    # index by remaining signals and remaining wins (clamp negatives to zero)
    W=np.zeros((25,18))
    W[0,0]=1
    for _ in range(cap):
        a=W[:-1];b=np.column_stack([a[:,0],a[:,:-1]])
        u=(1-p)*W[1:]
        W[1:]=.5*(p*(a+b)+u+np.hypot(u,p*(b-a)))
    return W[24,17]
def retain(p,f,cap=6000):
    # f = per-site probability of a bad audit, independent across sites in this benchmark.
    if not f:return binom.sf(n-1,cap,p)
    a=(1-p)*(1-f)**5
    return (p/(1-a))**n*nbinom.cdf(cap-n,n,1-a)
if __name__=='__main__':
    power=binom.sf(16,24,.8)
    for p in [.01,.05,.10]:
        v,W=state(p),capped(p)
        fail=binom.cdf(n-1,6000,p)
        print('p cap envelope shortfall_bound imperfect_detection_90%',fmt(p,W,v,fail,state(p/(p+.9*(1-p)))))
        assert -.000000001<=v-W<=fail+1e-11
        for f in (0,1e-5,1e-4,.001):
            ok=retain(p,f)
            print('per_site_bad retained power unresolved_or_aborted',fmt(f,ok,ok*power,1-ok))
        print('expected_uncapped_attempts flag_entropy_bits',fmt(n/p,n/p*(-p*log2(p)-(1-p)*log2(1-p))))
    for two in (False,True):
        for size in (.04,.05):
            z=brentq(lambda p:state(p,two)-size,.00001,.3)
            print('two_tests size largest_sufficient_p',int(two),fmt(size,z))
    for p in (.005,.01,.02,.05):
        print('two_tests p envelope',fmt(p,state(p,True)))
    # Known apparatus setting bypass, predictable Z outputs on signal, tested ground otherwise.
    print('announced setting, N=6000 p=.05 reject',fmt(binom.sf(23,6000,.05)))
    # Compare calibration risk to average-error requirement.
    for p in (.01,.05):
        for target in (.9,.8):
            root=brentq(lambda f:retain(p,f)*power-target,0,.01)
            print('p power max independent per-site bad rate',fmt(p,target,root))
