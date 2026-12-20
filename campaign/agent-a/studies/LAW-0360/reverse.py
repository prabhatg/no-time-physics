"""Follow-up to #760 comment 7892690128. Trace support and absolute sampling."""
import numpy as np
from scipy.stats import chi2
rng=np.random.default_rng(360761)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def flux(U,modes):
    return np.array([[np.sum(abs(U[a,b])**2) for a in modes] for b in modes])
errors=[]
for _ in range(128):
    n=np.array([2,3,4,2])
    ends=np.cumsum(np.r_[0,n])
    modes=[slice(i,j) for i,j in zip(ends,ends[1:])]
    u=unitary(sum(n))
    f=flux(u,modes)
    assert np.max(abs(f[:3,3]-flux(u.T,modes)[3,:3]))<1e-13
    v=u@u.T
    t=flux(v,modes)
    h=flux(v.T,modes)[3,:3]
    p,l,m=n[:3]-t.diagonal()[:3]-h
    b=(p+m-l)/(2*p)
    direct=t[0,2]/(t[0,1]+t[0,2])
    first=2*np.array([np.sum(abs(v[a,9])**2) for a in modes[:3]])
    errors.append([abs(b-direct),np.max(abs(first-h))])
assert max(np.array(errors)[:,0])<1e-12
print('128 full rank inversions < 1e-12, median maximum hidden trace error if using one X column %.7f'%np.median(np.array(errors)[:,1]))
# P L M X1 X2. X1 always reflected. X2 exchanges with M or L. Elastic deficits same.
for perm in [[1,0,4,3,2],[2,4,0,3,1]]:
    f=flux(np.eye(5)[perm],[slice(i,i+1) for i in range(3)]+[slice(3,5)])
    print('traces',*np.diag(f),'visible branch',f[0,2]/(f[0,1]+f[0,2]))
# absolute count at a calibrated FOUR-volume and KNOWN efficiency
for n in [100,10000]:
    lo,hi=chi2.ppf(.025,2*n)/2,chi2.ppf(.975,2*(n+1))/2
    for eff in [1,.01]:
        print('N,eff, equal-tail 95% spacing / V^(1/4)',n,eff,'%.8f %.8f'%((eff/hi)**.25,(eff/lo)**.25))
