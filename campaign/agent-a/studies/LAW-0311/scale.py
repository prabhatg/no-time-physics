import numpy as np
from math import sqrt
from scipy.sparse import csr_matrix
from scipy.linalg import eigh
rng=np.random.default_rng(3116603)
def log(*xs):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in xs),flush=True)
def layer(mask):
    j=np.zeros(5,dtype=int);j[0]=len(mask)
    for end,b in enumerate(mask):
        for mid in range(end):
            if (b>>mid)&1:
                k=sum(((b>>i)&(mask[i]>>mid)&1) for i in range(mid+1,end))
                if k<4:j[k+1]+=1
    return j
def lab(t):
    m=[(1<<i)-1 for i in range(4)]
    m+=[15+(b<<4) for b in (0,0,1,t)]
    m+=[255]
    return layer(m)
P,S=lab(2),lab(7)
log('labs',*P,*S)
def order(x):
    n=len(x);rows=[];vals=[];cols=[]
    z=np.array([n,0,0,0,0])
    # Count earlier x in each open interval while scanning successors by v.
    for i in range(n-1):
        t=x[i+1:]-x[i];j=np.flatnonzero(t>0)
        if not len(j):continue
        u=t[j]
        # Only the four smallest gaps so far can be in the first four layers.
        a=np.full(len(j),np.inf)
        for k in range(4):
            if k==0:old=np.zeros(len(j))
            else:old=a
            b=np.minimum.accumulate(u)
            a=np.r_[np.inf,b[:-1]]
            # rank k iff original gap above previous kth, below next one
            chosen=(t[j]>old)&(t[j]<a)
            z[k+1]+=chosen.sum()
            if k==0:
                w=j[chosen]+i+1
                rows.extend([i]*len(w));cols.extend(w);vals.extend(x[w]-x[i])
            u=np.maximum(a,u)
    A=csr_matrix((vals,(rows,cols)),shape=(n,n))
    return A+A.T,z
for n in [64,128,256,512,1024,2048]:
    for j in range(128):
        x=rng.random(n)
        C,z=order(x)
        if j==0 and n<=256:
            O=np.triu(x[:,None]<x[None,:],1)
            N=O.astype(int)@O
            assert all(z[i+1]==np.sum(O&(N==i)) for i in range(4))
            assert np.array_equal(np.triu(C.toarray())>0,O&(N==0))
        f=2*x-1;F=np.column_stack([np.ones(n),f])
        H=F.T@(C@F)/n
        neg=max(0,-np.linalg.eigvalsh(H)[0])
        r=z+P;s=z+S
        sine=np.linalg.norm(r[:,None]*s[None,:]-s[:,None]*r[None,:])/(np.sqrt(2)*np.linalg.norm(r)*np.linalg.norm(s))
        log('cover',n,j,neg,(1-sine)/2,*z)
        if j<8:
            w,V=eigh(C.toarray(),driver='evd')
            log('micro',n,j,(np.maximum(-w,0)@(V.T@f)**2)/n)
def count(n):
    m=int(n**.2)
    return m+int((m+1)**5<=n)
def rank(a):return np.argsort(np.argsort(a))
def chains(x,y,m):
    n=len(x);i=rank(x)*m//n;k=rank(y)*m**2//n;cell=i*m*m+k
    order=np.lexsort((x,cell))
    sizes=np.bincount(cell,minlength=m**3)
    r=np.empty(n,dtype=np.int64);r[order]=np.arange(n)-(np.cumsum(sizes)-sizes)[cell[order]]
    _,l,s=np.unique((k-i)*n+r,return_inverse=True,return_counts=True)
    ix=np.lexsort((x,l));same=np.diff(l[ix])==0
    assert max(s)<=m and np.all(np.diff(y[ix])[same]>0)
    return l,ix,s
for m in [3,4,6,8,10,12]:
    n=m**5
    for j in range(12):
        x=np.arange(n);y=rng.permutation(x)
        c=chains(x,y,m)
        mask=y<n//2;h=mask.sum();k=count(h)
        u=chains(x[mask],y[mask],k)
        a,b=c[0][mask],u[0]
        def score(f):
            return abs(np.sum(np.bincount(a,f)**2)/(n*m)-np.sum(np.bincount(b,f)**2)/(2*h*k))
        def sorted_pad(v,d):
            w=np.sort(np.bincount(v)/d)
            return np.pad(w,(h-len(w),0))
        log('strip',n,j,score(np.ones(h)),score(2*(x[mask]+.5)/n-1),abs(sorted_pad(a,m)-sorted_pad(b,k)).max())
