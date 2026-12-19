import numpy as np
import reader as r
from pathlib import Path
class Query:
    # Private implementation of order matvec. No labels or spacings returned.
    def __init__(self,U):
        self.idx=[(a,a.argsort()) for a in U.argsort(0).T]
    def __call__(self,x):
        def f(a):return a.sum(axis=0)-2*a.cumsum(axis=0)+a
        return .25*sum(f(x[i])[j] for i,j in self.idx)

def pair(U):
    return (U[:,None,0]<U[:,0])&(U[:,None,1]<U[:,1])
def rms(d):return np.sqrt((d*d).mean())
def discrepancy(x,y):return min(rms(x-y),rms(x+y))
def go(n,j):
    rng=np.random.default_rng(333000+100*j+n)
    inner=rng.uniform(-1,1,(n,2))
    whole=inner
    t0=inner.mean(1);x0=(inner[:,0]-inner[:,1])/2
    prev=1
    out=[];loc=[];dev=[]
    for L in [1.5,2,3]:
        N=int(n*L*L)
        pool=rng.uniform(-L,L,(4*(N-len(whole)),2))
        shell=pool[np.max(abs(pool),axis=1)>prev][:N-len(whole)]
        whole=np.vstack([whole,shell]);assert len(whole)==N
        prev=L
        ix=np.random.default_rng(123400+j+N).permutation(N)
        mask=ix<n;ii=ix[mask]
        order=pair(inner[ii])
        t,x,fail=r.coords(order)
        t0j,x0j=t0[ii],x0[ii]
        if L==1.5:
            tref=t[ii.argsort()];xref=x[ii.argsort()]
        loc.append([n,j,L,rms(t-t0j),discrepancy(x,x0j),fail,rms(t-tref[ii]),discrepancy(x,xref[ii])])
        D=Query(whole[ix])
        test=np.zeros(N);test[mask]=np.arange(n)
        assert np.allclose(D(test)[mask],.5*(order.astype(float)-order.T)@test[mask])
        vals=r.host(D,mask)
        for z in [1,1.4]:
            block=r.restriction(vals,mask,z)
            for shift in [0,1]:
                alg=r.algebra(block,shift)
                key=[n,j,L,z,shift]
                dev.append([*key,*r.detector(alg[3])])
                for oracle,(T,X) in enumerate([(t,x),(t0j,x0j)]):
                    out.append([*key,oracle,*r.scores(T,X,alg)])
    print(n,j,flush=True)
    return out,loc,dev
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        rows=p.starmap(go,[(n,j) for n in [512,1024] for j in range(8)],chunksize=1)
    for k,name in enumerate(['profiles','ranks','lines']):
        np.savetxt(name+'.dat',np.vstack([a[k] for a in rows]),fmt='%.12g')
