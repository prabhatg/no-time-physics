import numpy as np
import ctypes as c
import sys, math
rng=np.random.Generator(np.random.PCG64(222012))
f=c.CDLL(sys.argv[1]).layers
f.argtypes=[c.c_void_p,c.c_int,c.c_void_p,c.c_int]
f.restype=None
def run(x,prune=1):
    x=np.ascontiguousarray(x)
    out=np.empty(len(x),dtype=np.int32)
    f(x.ctypes.data,len(x),out.ctypes.data,prune)
    return out
def sample(q,T):
    # homogeneous proposal on age × shrinking comoving ball, then Poisson thinning
    n=rng.poisson(q*4*np.pi*T/3)
    age=rng.random(n)*T
    keep=rng.random(n)<(-np.expm1(-age))**3
    d=np.expm1(np.sort(age[keep]))
    z=2*rng.random(len(d))-1
    phi=2*np.pi*rng.random(len(d))
    r=d*np.cbrt(rng.random(len(d)))
    t=r*np.sqrt(1-z*z)
    return np.column_stack([d,t*np.cos(phi),t*np.sin(phi),r*z])
print('q,age,trial,events,links,one,two,three,more,boost_disagreements,full_check,diamond_events,diamond_links')
for q,trials in [(100,256),(10000,32)]:
    for T in [1,3,6]:
        for i in range(trials):
            x=sample(q,T)
            m=run(x)
            z=np.linalg.norm(x[:,1:],axis=1)+x[:,0] < np.expm1(T)
            full=int(i<4 and q==100)
            if full: assert np.array_equal(m,run(x,0))
            # Passive boost of coordinates and of entire sample boundary.
            b=x.copy()
            b[:,0]=2*x[:,0]-math.sqrt(3)*x[:,1]
            b[:,1]=2*x[:,1]-math.sqrt(3)*x[:,0]
            perm=b[:,0].argsort()
            errors=np.count_nonzero(run(b[perm])!=m[perm])
            assert not errors
            print(q,T,i,len(x),*np.bincount(m,minlength=5),errors,full,z.sum(),((m==0)&z).sum(),sep=',')
