from common import sample,grid,diamonds
import numpy as np
from scipy.special import ive,i0e
def ratio(k,w):return ive(k,w)/i0e(w)
def logz(w):return w+np.log(i0e(w))
def one(w):return w*ratio(1,w)-logz(w)
def prepare(d,n,j):
    p,o=grid(d,round(n**(1/d))) if j==-1 else sample(d,n,j,'fixed')
    assert len(o)==n
    E,L,m=diamonds(o)
    if len(L):
        assert np.array_equal(E[L[:,0],0],E[L[:,2],0])
        assert np.array_equal(E[L[:,1],1],E[L[:,3],1])
        for a,b in [(0,1),(2,3)]:assert np.all(E[L[:,a],1]==E[L[:,b],0])
    return E,L,m
def peel(L,E):
    f=np.arange(len(L))
    while len(f):
        deg=np.bincount(L[f].ravel(),minlength=E)
        nextf=f[(deg[L[f]].min(axis=1)>1)]
        if len(nextf)==len(f):break
        f=nextf
    return f
def bounds(E,L,m):
    w=.75**(m-2)
    lo,hi=ratio(1,w),ratio(1,w)
    lq,hq=ratio(2,w),ratio(2,w)
    ent=one(w)
    f=peel(L,len(E))
    mass=ent.sum()-ent[f].sum()
    dl=dh=mass
    if len(f):
        K=L[f]; v=w[f]
        strength=np.bincount(K.ravel(),weights=v.repeat(4),minlength=len(E))
        t=strength[K].min(axis=1)
        hi[f]=ratio(1,t)
        hq[f]=ratio(2,t)
        # Triangular independent rows via distinct last nonzero column under some ordering.
        def independent(priority):
            a=np.zeros(len(E));pivot=K[np.arange(len(K)),priority[K].argmax(axis=1)]
            np.maximum.at(a,pivot,ent[f]);return a.sum()
        rng=np.random.default_rng(185)
        dl+=max(independent(a) for a in [np.arange(len(E)),-np.arange(len(E)),np.argsort(np.argsort(-strength)),rng.permutation(len(E))])
        dh+=(hi[f]@v-logz(v).sum())
    a=m==2
    def avg(t):return np.mean(t[a]) if np.any(a) else np.nan
    assert dl<=dh+1.e-8 and np.all(hi>=lo-1.e-13) and np.all(hq>=lq-1.e-13)
    return np.r_[len(E),len(L),len(f),a.sum(),np.sum(a[f]),ent.sum(),dl,dh,w@lo,w@hi,avg(lo),avg(hi),avg(lq),avg(hq)]
def fmt(y):return ' '.join('%.9g'%i for i in y)
if __name__=='__main__':
    print('d N seed smeared edges faces core minimal coreMinimal D_indep D_lo D_hi 2E_lo 2E_hi avgV1_lo avgV1_hi avgV2_lo avgV2_hi')
    for d in [2,4]:
      for n in [81,256,625]:
        for j in range(-1,12):
            E,L,m=prepare(d,n,j)
            for k in [0,1]:
                a=(k==1)|(m==2)
                print(d,n,j,k,fmt(bounds(E,L[a],m[a])))
