import numpy as np
from flint import arb as A,ctx
ctx.prec=150
rng=np.random.default_rng(656309)
def log(*xs):
    print(*[format(x,'.10g') if isinstance(x,(float,np.floating)) else x for x in xs])
def cover(x):
    # Scan successors by rising v, each new minimum above x_i is a cover.
    n=len(x);a=np.zeros((n,n))
    for i in range(n-1):
        t=x[i+1:]-x[i]
        w=np.minimum.accumulate(np.where(t>0,t,np.inf))
        a[i,i+1:]=np.where(t==w,t,0.)
    return a+a.T
def pos(a):
    v,u=np.linalg.eigh(a)
    return (u*np.maximum(v,0))@u.T
for n in [32,128,512,1024]:
    rows=[]
    for j in range(8):
        x=rng.random(n);a=cover(x)
        f=2*x-1;F=np.column_stack([np.ones(n),f])
        M=F.T@a@F/n;v=a@f;w=a@v
        m1=f@v/n;m2=v@v/n;m4=w@w/n
        z=pos(M)[1,1];y=f@pos(a)@f/n
        assert 2*y+1e-10>=m1+m2**1.5/np.sqrt(m4)
        assert m4<=(a.sum(0)**4).mean()+1e-10
        assert np.linalg.norm(pos(M)-np.diag([1,0]))<=np.linalg.norm(M-np.diag([1,0]))+1e-10
        rows.append([m1,m2,m4,y,z])
        log('test',n,j,*rows[-1])
    log('average',n,*np.mean(rows,axis=0))
t=A(2)/15
print('limit bound',(t*t.sqrt()/(2*(A(19)/3).sqrt())).str(13))
def chains(x,y,m):
    n=len(x);i=x//(m**4);k=y//(m**3)
    cell=i*m*m+k
    order=np.lexsort((x,cell))
    r=np.arange(n)
    start=np.cumsum(np.bincount(cell,minlength=m**3))-np.bincount(cell,minlength=m**3)
    rank=np.empty(n,dtype=np.int64);rank[order]=r-start[cell[order]]
    key=(k-i)*n+rank
    _,label,length=np.unique(key,return_inverse=True,return_counts=True)
    assert max(length)<=m and sum(length)==n
    idx=np.lexsort((x,label));same=np.diff(label[idx])==0
    assert np.all(np.diff(y[idx])[same]>0)
    f=2*(x+.5)/n-1;g=2*(y+.5)/n-1
    value=lambda h:np.sum(np.bincount(label,h)**2)/(n*m)
    log('chain',m,n,len(length),int(max(length)),sum(length**2)/(n*m),value(f),value(g))
for m in [2,4,8,12,16]:
    x=np.arange(m**5);y=rng.permutation(x)
    chains(x,y,m);chains(y,x,m)
