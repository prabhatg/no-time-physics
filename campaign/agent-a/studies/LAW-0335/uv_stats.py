"""Paired replay summaries. Family is the independent unit, not a row."""
import numpy as np
from scipy.stats import t
A=np.loadtxt('uv.dat')
assert A.shape==(18,37) and np.isfinite(A).all() and max(A[:,3])<=520
def ci(tag,v):
    mean=v.mean(0); half=t.ppf(.975,2)*v.std(0,ddof=1)/np.sqrt(3)
    print(tag,'mean',*np.round(mean,8),'half95',*np.round(half,8))
    return mean,half
for z in (1,1.4):
    v=[]
    for n in [500,1000,2000]:
        a=A[(A[:,1]==n)&(A[:,2]==z)]
        assert np.array_equal(a[:,0],np.arange(3))
        # globally clipped and doubly clipped state errors, consistency, transfer, gain
        b=a[:,[10,11,12,15,16,17,34,36,20]]
        v.append(b)
        ci((z,n),b)
        ci((z,n,'gains'),a[:,18:24])
    for k,h in [(2,0),(1,0),(2,1)]:
        m,e=ci((z,'change',k,h),v[k]-v[h])
        print('resolved decreases',*(m+e<0))
    print('gates',*(v[-1].mean(0)[[6,7]]<[.1,.25]),abs(v[-1].mean(0)[8]-1)<.05)
import sys
if '--bins' in sys.argv:
    B=np.loadtxt('uv_bins.dat')
    assert B.shape==(18,16) and np.isfinite(B).all()
    assert np.array_equal(A[:,:3],B[:,:3])
    assert (A[:,12]>=B[:,15]).all()
    for z in (1,1.4):
        v=[]
        for n in [500,1000,2000]:
            b=B[(B[:,1]==n)&(B[:,2]==z)]
            c=b[:,[7,9,13,14,15]]
            v.append(c)
            ci(('bins',z,n),c)
        ci(('bins',z,'endpoint change'),v[2]-v[0])
