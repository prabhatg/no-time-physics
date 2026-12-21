"""Exploratory finite records. Exact predecessor comparisons on two random halves."""
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree
rng=np.random.default_rng(392)
def draw(n,D):
    t=rng.beta(D-3,4,n)
    x=rng.normal(size=(n,3))
    x*=((1-t)*rng.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    return t,x
def classify(n,D):
    t,x=draw(n,D)
    u,z=draw(n,D)
    counts=np.zeros(n,dtype=int)
    # Exact search in balls enclosing the cone in each thin time slab.
    for i in range(40):
        mask=(u>=i/40)&(u<(i+1)/40)
        if not mask.any():continue
        a,b=u[mask],z[mask]
        active=np.flatnonzero((t>i/40)&(counts<=n*.02))
        near=cKDTree(b).query_ball_point(x[active],t[active]-i/40)
        lengths=np.fromiter(map(len,near),int)
        if not lengths.sum():continue
        L,R=np.repeat(active,lengths),np.concatenate(near).astype(int)
        d=x[L]-b[R]
        match=np.einsum('ij,ij->i',d,d)<np.maximum(t[L]-a[R],0)**2
        counts+=np.bincount(L[match],minlength=n)
    return t,x,counts/n
def read(A,B):
    y=A.mean()**(1/3)
    if y<=0 or y>=1 or not (A&B).any():return None
    q=(A&B).sum()/A.sum()
    s=brentq(lambda r:1-.75*r+r**3/16-q,0,2)
    return y*s/(1-y)
for n in (1024,4096,16384):
    results=[]
    for trial in range(16):
        t,x,p=classify(n,12)
        mask=abs(p-.005)<.004*(n/1024)**(-1/6)
        def past(u):return np.linalg.norm(x[mask]-[u,0,0],axis=1)<.85-t[mask]
        r=read(past(-.10),past(.10))
        print("trial R id accepted A B both estimate",2*n,trial,int(mask.sum()),int(past(-.10).sum()),int(past(.10).sum()),int((past(-.10)&past(.10)).sum()),"missing" if r is None else "%.8f"%r)
        if r is not None:results.append(abs(r*.75-1))
    print('R valid/16 16-50-84 pct relative absolute error',2*n,len(results),*['%.6f'%q for q in np.quantile(results,[.16,.5,.84])])
