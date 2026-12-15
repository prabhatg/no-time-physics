import ctypes as c,sys
import numpy as np
from common import sample,grid,intervals
hist=c.CDLL(sys.argv[1]+'/stats.so').histogram
ptr=lambda t:np.ctypeslib.ndpointer(t,flags='C_CONTIGUOUS')
hist.argtypes=[c.c_int,ptr(bool),ptr(float),ptr(np.int64),ptr(float),ptr(float),c.c_bool]
hist.restype=None
for d in [2,4]:
    for kind,ns,R in [('poisson',[128,512,2048],24),('fixed',[81,256,625],12),('grid',[81,256,625],1)]:
        for n in ns:
            for rep in range(R):
                x,A=grid(d,round(n**(1/d))) if kind=='grid' else sample(d,n,rep,kind)
                N=len(x)
                w=(x[:,0]-1)**2 if d==4 and kind=='poisson' else np.zeros(N)
                out=np.zeros(N,np.int64); ends=np.zeros(N);mid=np.zeros(N)
                hist(N,np.ascontiguousarray(A),w,out,ends,mid,bool(w.any()))
                assert out.sum()==A.sum()
                if rep==0 and n<512:
                    k=intervals(A)[A]
                    assert np.array_equal(out,np.bincount(k,minlength=N))
                    a,b=np.nonzero(A)
                    assert np.allclose(ends,np.bincount(k,w[a]+w[b],minlength=N))
                    assert np.allclose(mid,np.bincount(k,((A*w)@A)[A],minlength=N))
                K=out.nonzero()[0]
                print(d,kind,n,rep,N,'%.13g'%w.sum(),' '.join('%d:%d:%.13g:%.13g'%(k,out[k],ends[k],mid[k]) for k in K))
