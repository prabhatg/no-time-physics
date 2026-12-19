"""Analytically average the common marked-link law conditional on each realized order."""
import numpy as np
from scipy.special import j0,hyp1f1
import ctypes as ct
import sys
from collections import defaultdict
lib=ct.CDLL(sys.argv[1])
lib.dressed.argtypes=[ct.c_int,ct.c_void_p,ct.c_double,ct.c_int,ct.c_void_p]
lib.dressed.restype=ct.c_double
def log(*a):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in a))
def weights(k,f):
    a=np.arange(k+1)*2*np.pi/(3*k)
    u=2*np.exp(1j*a)+np.exp(-2j*a)
    v=1-f+f*np.array([u.real/3,(abs(u)**2-1)/8,(u*u-u.conj()).real/6])
    v[:,0]=1
    v[:,-1]=[1-1.5*f,1,1-1.5*f]
    return v
def run(p,rho,k,g):
    p=np.ascontiguousarray(p,dtype=np.int32)
    return lib.dressed(len(p),p.ctypes.data,-.5/rho,k,g.ctypes.data)
def trial(P,rho,b):
    # All geometric choices are defined in each laboratory's own null coordinates.
    X=P[P[:,0].argsort()]
    u,v=X[:,0],X[:,1]
    rank=v.argsort().argsort()
    out={}
    for t in [.5,1,2,3]:
        sub=rank[(u<b*t)&(v<t/b)]
        out['population',0,t,0]=len(sub)
        for k,w in kernels.items():out['open',k,t,0]=run(sub,rho,k,w[0])
    for R in [.5,1,2,4,5]:
        H=np.count_nonzero(v<R/b)
        for T in [2,4]:
            r=H-rank[u<T*b]
            out['N',0,R,T]=np.count_nonzero(r>0)
            for k in [1,16]:
                val=kernels[k][:,np.clip(r,0,k)].prod(axis=1)
                for tag,x in zip(['3','8','6'],val):out[tag,k,R,T]=x
    return out
def analytic(tag,k,x,T):
    if tag=='population':return rho*x*x/2
    if tag=='N':return rho*x*T/2
    if tag=='open':
        if k==0:return j0(x)
        return hyp1f1(.5/sigma,1,-sigma*x*x/2)
    return 1 if tag=='8' else np.exp(-sigma*x*T/2)
if __name__=='__main__':
    rng=np.random.default_rng(3146661)
    kernels={0:np.ones((1,1)),1:weights(1,.1),16:weights(16,.1)}
    M=512
    for rho in [2,8,32]:
        sigma=.15*rho
        for b in [1,4,16]:
            data=defaultdict(list)
            for j in range(M):
                P=rng.uniform(0,6,(rng.poisson(18*rho),2))*[b,1/b]
                d=trial(P,rho,b)
                if j<8:assert d==trial(P*[16,1/16],rho,16*b)
                for key,x in d.items():data[key].append(x)
                if j==0:print('keys',rho,b,' '.join('/'.join(map(str,key)) for key in d))
                log('sample',rho,b,j,len(P),*d.values())
            if b==1:baseline={}
            for key,ls in data.items():
                tag,k,x,T=key
                a=np.array(ls);mean=a.mean();se=a.std(ddof=1)/np.sqrt(M)
                if b==1:baseline[key]=mean,se
                y,s=baseline[key]
                z=(mean-y)/max(1e-15,np.hypot(s,se))
                ref=analytic(*key) if k!=16 else None
                fail=abs(mean-y)>6*np.hypot(s,se)+1e-8
                mismatch=ref is not None and abs(mean-ref)>6*se+1e-8
                log('mean',rho,b,*key,mean,se,z,ref,int(fail),int(mismatch))
            for t in [.5,1,2,3]:
                for k in [0,1,16]:
                    a=np.array(data['open',k,t,0])
                    # Finite curvature proxy. Negative value retained, never square rooted.
                    h=4*(1-a)/t**2
                    log('curvature',rho,b,t,k,h.mean(),h.std(ddof=1)/np.sqrt(M))
            for R in [.5,1,2,4,5]:
                for k in [1,16]:
                    for tag in ['3','8','6']:
                        a=np.array(data[tag,k,R,2]);d=np.array(data[tag,k,R,4])
                        if d.mean()<=6*d.std(ddof=1)/np.sqrt(M) or a.mean()<=6*a.std(ddof=1)/np.sqrt(M):
                            log('unresolved',rho,b,R,k,tag)
                        else:
                            log('slope',rho,b,R,k,tag,np.log(a.mean()/d.mean())/2,
                                (a/a.mean()-d/d.mean()).std(ddof=1)/(2*np.sqrt(M)))
