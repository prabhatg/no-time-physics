"""Forecasts only. One designated slot or pair per independent reset."""
from math import pi,sqrt,cos,log
from scipy.stats import binom,beta
from scipy.linalg import expm
import numpy as np
def cutoff(n,p):
    k=1+int(binom.isf(.001,n,p))
    assert binom.sf(k-1,n,p)<=.001<binom.sf(k-2,n,p)
    return k
p0=2/3
n=3000
k=cutoff(n,p0)
print("majority trials",n,"threshold",k,"size %.9g"%binom.sf(k-1,n,p0))
for N in range(1,5):
    p=p0+1/(3*(2*N-1))
    r=round(n*p)
    ll=r*log(p/p0)+((n-r)*log((1-p)/(1-p0)) if r<n else 0)
    # Uniform on f in [0,1], p=2/3+f/(3N)
    a,b=2001,1001
    lo,hi=beta.cdf([p0,p0+1/(3*N)],a,b)
    upper=3*N*(beta.ppf(lo+.95*(hi-lo),a,b)-p0)
    cp=3*N*(beta.ppf(.95,2001,1000)-p0)
    print("N %d p %.8f wins %d log10LR %.5f power %.9f lost1pct %.9f Bayes95 %.6f CP95 %.6f"%
        (N,p,r,ll/log(10),binom.sf(k-1,n,p),binom.sf(k-1,n,.99*p),upper,cp))
    # Additional physically matched model with unknown conversion efficiency.
    g=N/(2*N-1)
    hi2=beta.cdf(p0+g/(3*N),a,b)
    adj=3*N*(beta.ppf(lo+.95*(hi2-lo),a,b)-p0)
    print("matched fraction %.7f Bayes95 %.6f conversion95 %.6f"%(g,adj,adj/g))
    if N>=2:
        pair=(N-1)/(4*(2*N-1))
        K=cutoff(n,1/16)
        print("pair %.9f cutoff %d size %.9f power %.9f"%(pair,K,binom.sf(K-1,n,1/16),binom.sf(K-1,n,pair)))
B=np.array([[-1,0],[1,-1],[0,1]])
D=np.block([[np.zeros((3,3)),B],[B.T,np.zeros((2,2))]])
v=np.array([1,1,1,0,0])/sqrt(3)
for x in [0,pi/4,pi/2,pi]:
    U=expm(-1j*x*D)
    assert np.allclose(U.conj().T@U,np.eye(5),atol=1e-12,rtol=0)
    assert np.linalg.norm(U@v-v)<1e-12
    a=(abs(U[:3,:3])**2).sum()/3
    assert abs(a-(1+cos(x)**2+cos(sqrt(3)*x)**2)/3)<1e-12
    print("gt/pi %.2f vertex %.9f empty %.9f predicted %.9f ordered %.9f"%(x/pi,a,(1-a)/2+a/12,p0+a/9,p0))
