"""Common LAW-0185 intervals. Only the sampler and the external scorers use coordinates."""
import numpy as np
from scipy.sparse import csr_matrix
def sample(d,n,rep,kind='poisson'):
    assert d in (2,4) and kind in ('poisson','fixed')
    rng=np.random.default_rng([185403,d,n,rep,int(kind=='fixed')])
    N=int(rng.poisson(n)) if kind=='poisson' else n
    s=rng.random(N)**(1/d)
    t=np.where(rng.random(N)<.5,s,2-s)
    u=rng.normal(size=(N,d-1))
    v=u*(s*rng.random(N)**(1/(d-1))/np.linalg.norm(u,axis=1))[:,None]
    P=np.column_stack([t,v])[t.argsort()]
    return P,relation(P)
def relation(P):
    a=P[:,0]; r=np.empty((len(a),len(a)),bool)
    for i in range(0,len(a),128):
        j=slice(i,i+128)
        dt=a-a[j,None]
        d2=sum((p-p[j,None])**2 for p in P.T[1:])
        r[j]=(dt>0)&(dt**2>d2)
    return r
def intervals(R):
    c=csr_matrix(R,dtype=np.int32)
    return (c@c).toarray()
def covers(R):
    return R & (intervals(R)==0)
def diamonds(R):
    count=intervals(R)
    L=R & (count==0)
    E=np.argwhere(L)
    e=np.full(R.shape,-1,dtype=int)
    e[L]=np.arange(len(E))
    i,j=E.T
    # Join covers on the middle atom. Sort lexicographically by the two ends, then middle.
    out=np.bincount(i,minlength=len(L))
    offsets=np.r_[0,np.cumsum(out)]
    a=np.repeat(np.arange(len(i)),out[j])
    pos=np.arange(len(a))-np.repeat(np.cumsum(out[j])-out[j],out[j])
    b=offsets[j[a]]+pos
    pair=i[a]*len(L)+j[b]
    k=np.argsort(pair,kind='stable')
    pair=pair[k];a=a[k];b=b[k]
    if not len(k):return E,np.empty((0,4),int),np.empty(0,int)
    start=np.flatnonzero(np.r_[True,np.diff(pair)!=0])
    size=np.diff(np.r_[start,len(k)])
    v=np.arange(len(k))-np.repeat(start,size)
    last=np.repeat(np.arange(len(k)),v)
    first=last-v[last]+np.arange(len(last))-np.repeat(np.cumsum(v)-v,v)
    rows=np.column_stack([a[first],b[first],a[last],b[last]])
    return E,rows,count[i[a[first]],j[b[first]]]
def grid(d,m):
    a=np.indices((m,)*d).reshape(d,-1).T
    o=a.sum(1).argsort(kind='stable')
    p=a[o]
    R=np.ones((len(p),)*2,bool)
    for u in p.T:R &= u[:,None]<=u
    np.fill_diagonal(R,False)
    return p,R
