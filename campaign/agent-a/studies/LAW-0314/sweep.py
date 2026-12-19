import numpy as np
import ctypes as c
import sys
lib=c.CDLL(sys.argv[1])
lib.evolve.argtypes=[c.c_int,c.c_int,c.c_double,c.c_void_p,c.c_void_p]
lib.evolve.restype=None
lib.endpoint.argtypes=[c.c_int,c.c_double,c.c_void_p]
lib.endpoint.restype=c.c_double
def log(*a):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in a))
def ranks(p):return np.asarray(p,dtype=np.int32,order='C')
def endpoint(p,x):return lib.endpoint(len(p),x,p.ctypes.data)
def apply(p,h,x):
    y=np.array(h,dtype=np.float64,order='C',copy=True)
    lib.evolve(len(p),y.shape[1],x,p.ctypes.data,y.ctypes.data)
    return y
def incidence(p):return np.tril(p[:,None]>p).astype(float)
if __name__=='__main__':
    rng=np.random.default_rng(314667)
    for n in [16,32,64,128]:
        for j in range(8):
            p=ranks(rng.permutation(n))
            C=incidence(p);x=.125
            d=np.eye(n)+C*x
            S=np.linalg.inv(d)
            K=S@C/2
            h=rng.standard_normal((n,2))
            e=apply(p,h,x)
            assert np.max(abs(S@h-e))<1e-8
            assert abs(.5-x*(S@np.ones(n)*.5).sum()-endpoint(p,x))<1e-8
            assert abs(apply(p,h.sum(1,keepdims=True),x).ravel()-e.sum(1)).max()<1e-8
            assert abs(apply(p,C/2,x)-K).max()<1e-8
            # Count-conditioned kernel entry, evaluated on every comparable pair.
            from scipy.special import eval_laguerre
            H=.5*eval_laguerre((C@C).astype(int),x)*C
            def state(A):
                J=A-A.T
                u,v=np.linalg.eigh(1j*J)
                W=(v*np.maximum(u,0))@v.conj().T
                assert np.linalg.eigvalsh(W).min()>-1e-9
                assert abs(W-W.T-1j*J).max()<1e-9
                assert abs(J*(1-C-C.T)[:len(A),:len(A)]).max()<1e-10
                return W
            r=n//2
            W=state(K);state(H)
            Y=state(K[:r,:r])
            log('host n j poleNorm countResidual stateChangeRelative',n,j,np.linalg.norm(K),np.linalg.norm(d@H-C/2),np.linalg.norm(Y-W[:r,:r])/np.linalg.norm(Y))
