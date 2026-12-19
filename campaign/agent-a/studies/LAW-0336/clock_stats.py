"""Family, not profile or cutoff, is the independent unit."""
import numpy as np
from scipy.stats import t
data=np.loadtxt('clock.dat')
assert data.shape==(168,28) and np.isfinite(data).all()
def summary(name,x):
    d=t.ppf(.975,5)/np.sqrt(6)
    print(name,'mean',*np.round(x.mean(0),7),'half95',*np.round(x.std(0,ddof=1)*d,7))
def table(z,extra,num,floor=1e-10):
    a=data[(data[:,2]==z)&(data[:,10]==floor)&(data[:,11]==extra)&(data[:,12]==num)]
    assert np.array_equal(a[:,1],np.arange(6))
    return a
for z in (1,1.4):
    p=table(z,0,0)
    summary(('ranks, lift correction, spill, phase closure, t,x',z),p[:,[4,5,6,7,8,9]])
    print('largest lift discrepancy',max(p[:,7]))
    for extra in (0,1):
        ref=table(z,extra,0)
        for num in range(2 if extra else 5):
            a=table(z,extra,num)
            assert (a[:,17]==(a[:,16]<=2+1e-8)).all()
            assert (a[a[:,17]==0,18:]==-1).all()
            print('cut, extra, state, valid, min d, max d',z,extra,num,int(sum(a[:,17])),min(a[:,16]),max(a[:,16]))
            summary('cov,comm,phase,d,minimum isotropic lift',np.c_[a[:,13:17],np.maximum(a[:,16]/2-1,0)])
            if not a[:,17].all():continue
            summary('identity,transfer,4 gains,field gap,absolute transfer gap',a[:,20:])
            summary('paired signed transfer and cubic gain', (a-ref)[:,[21,25]])
            sensitivity=np.max(abs(a[:,20:]-table(z,extra,num,1e-13)[:,20:]))
            print('max floor response change',sensitivity)
            if num==1:
                print('field and transfer gates',a[:,26].mean()<.1,a[:,27].mean()<.05)
