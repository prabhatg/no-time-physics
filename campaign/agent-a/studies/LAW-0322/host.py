import numpy as np,sys
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh,expm_multiply
from functools import lru_cache
from staggered import graph
from pathlib import Path
rng=np.random.default_rng(318674)
rho=48
def order(dx,dt,n,b):
    # In the covering space transform the laboratory and its periodic identification together.
    r=(dx+n/2)%n-n/2
    return ((dt+r)*b>0)&((dt-r)/b>0)
def cycle(A):
    if not np.all(A.sum(1)==2):return False
    r={0}
    for _ in A:r.update(np.where(A[list(r)].any(0))[0].tolist())
    return len(r)==len(A)
def sample(n,b):
    x=np.arange(n)+rng.uniform(-.15,.15,n)
    M=rng.poisson(rho*n*1.5)
    y=rng.uniform(0,n,M); t=rng.uniform(0,1.5,M)
    def get(b):
        S=order(y[:,None]-x,t[:,None],n,b)
        k=order(y[:,None]-y,t[:,None]-t,n,b).sum(1)
        return S,k
    S,k=get(b)
    if b!=1:
        S1,k1=get(1);assert np.array_equal(S,S1) and np.array_equal(k,k1)
    stats=[M]
    cap=round(60*rho/48)
    for h in (12,cap,M):
        s=S[(k<=h)&(S.sum(1)==2)].astype(int)
        A=s.T@s>0;np.fill_diagonal(A,False)
        stats.extend([A.sum()/n,int(cycle(A))])
        if h==cap:primary=A
    if not cycle(primary):return stats,None,x,S,k
    # Start and choice of orientation are apparatus inputs. Traverse observed edges.
    perm=[0,1] if primary[0,1] else [0,np.flatnonzero(primary[0])[0]]
    while len(perm)<n:
        opts=set(np.flatnonzero(primary[perm[-1]]))-set(perm)
        assert len(opts)==1
        perm.append(opts.pop())
    a=S[:,perm];d=np.roll(a,-1,axis=1)
    w=2*(np.sqrt((a.sum(0)+d.sum(0))/(2*rho))-np.sqrt((a&d).sum(0)/rho))
    assert np.all(w>0)
    # Only after reconstruction compare with hidden coordinates.
    exact=np.diff(np.r_[x,x[0]+n])
    assert perm==list(range(n))
    return stats,(w,np.sqrt(np.mean((w-exact)**2))),x,S,k
