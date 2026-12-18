"""Generate all order interval histograms, with no forced tips."""
import numpy as np,ctypes as ct,sys
from pathlib import Path
lib=ct.CDLL(sys.argv[1])
f=lib.intervals
f.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
f.restype=None
def sprinkle(r,n):
    a=r.random(n)**.25
    t=(1-a)*r.choice([-1.,1.],n)
    v=r.standard_normal((n,3))
    v*=((a*r.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
    return np.column_stack([t,v])[np.argsort(t)].copy(order='C')
def hist(x):
    n=len(x)
    h=np.zeros(n,dtype=np.int64)
    f(n,x.ctypes.data,h.ctypes.data)
    if n<220:
        dt=x[None,:,0]-x[:,None,0]
        m=((dt>0)&(dt**2>np.sum((x[:,None,1:]-x[None,:,1:])**2,axis=2)))
        a=m.astype(np.int32)
        assert np.array_equal(h,np.bincount((a@a)[m],minlength=n))
    return h
for M in (128,512,2048):
    rng=np.random.default_rng(301000+M)
    with open('raw%d.txt'%M,'w') as out:
        for i in range(1024):
            n=rng.poisson(M)
            h=hist(sprinkle(rng,n))
            print(n,*np.trim_zeros(h,'b'),file=out)
    print('completed',M,flush=True)
