"""External marks use an embedding, readers use incidence, scorers use embedding again."""
from collections import defaultdict
import json,sys
import numpy as np
from scipy.special import gammaln,bdtr
from scipy.optimize import brentq
from common import intervals,relation
from shared import D,Ns,reps,get
from functools import lru_cache

@lru_cache(None)
def MM(k,c):
    if k<2 or c==0:return None
    if 2*c==k*(k-1):return 1.
    target=np.log(2*c/(k*(k-1)))
    return brentq(lambda d:np.log(d/2)+gammaln(d)+gammaln(d/2)-gammaln(3*d/2)-target,1.,64.)

def paths(R):
    # Number of edges in a longest chain between any two endpoints, zero if unrelated.
    H=np.zeros(R.shape,np.int16)
    for i in np.argsort(-R.sum(0)):
        j=np.nonzero(R[i])[0]
        if len(j):H[i,j]=1+H[j][:,j].max(axis=0)
    return H

def mark(d,temporal,x,boost,offset=0.):
    z=np.zeros((2,d));z[:,0]=1
    delta=np.zeros(d)
    c,h=(1.25,.75) if boost else (1.,0.)
    delta[:2]=[c,h] if temporal else [h,c]
    if offset:z[:,2]=offset
    return z+np.array([[-x],[x]])*delta

def attach(P,M):
    # R[i,m] and R[m,i] without constructing relations unrelated to the mark.
    dt=M[:,0]-P[:,None,0]
    r=((P[:,None,1:]-M[:,1:])**2).sum(2)
    return (dt>0)&(dt**2>r),(dt<0)&(dt**2>r)

def warp(P):
    # Input tip times 0,2. The conformal map acts in units of T.
    a=P/2;u=1+a[:,0]
    den=u*u-(a[:,1:]**2).sum(1)
    Y=2*a/den[:,None]
    Y[:,0]=2-2*u/den
    return 2*Y

def truth(M):
    delta=M[0]-M[1]
    return np.sqrt(abs(delta[0]**2-delta[1:]@delta[1:]))/2

def clock(R,interior):
    G=R[np.ix_(interior,interior)]
    t=np.argsort(G.sum(0))
    h=np.zeros(len(t),int)
    for i in t:h[i]=1+h[G[:,i]].max(initial=0)
    return int(h.max(initial=0))

def choose(K,H,a,b,n):
    i,j=np.where(a)[0],np.where(b)[0]
    W=K[np.ix_(i,j)]
    minimum=int(W.min())
    p,q=np.where(W==minimum)
    x,y=i[p],j[q]
    # Symmetric tie breaker on shuffled endpoint labels.
    rank=np.minimum(x,y)*(n+2)+np.maximum(x,y)
    m=rank.argmin()
    return minimum,int(H[np.ix_(i,j)].min()-1),int(x[m]),int(y[m])

def enclosing(R,H,K,a,b):
    n=len(R)-2
    low,h,i,j=choose(K,H,a,b,n)
    assert choose(K.T,H.T,b,a,n)==(low,h,j,i)
    I=R[i]&R[:,j]
    assert I.sum()==low
    dim=MM(low,int(R[np.ix_(I,I)].sum()))
    return low,h,i,j,dim

def record(d,n,r):
    P,R=get(d,n,r)
    rng=np.random.default_rng([188,1,d,n,r])
    lab=rng.permutation(n)
    P,R=P[lab],R[np.ix_(lab,lab)]
    assert np.array_equal(relation(warp(P)),R)
    # First and last are exterior reference tips, not part of n.
    X=np.zeros((n+2,d));X[1:-1]=P;X[-1,0]=2
    S=np.zeros((n+2,n+2),bool)
    S[1:-1,1:-1]=R;S[0,1:]=1;S[:-1,-1]=1
    K=intervals(S)
    H=paths(S)
    assert np.array_equal(H.T,paths(S.T))
    assert np.array_equal(K.T,intervals(S.T))
    full=int(H[0,-1]-1)
    assert full==clock(R,np.ones(n,bool))
    dim=MM(n,int(R.sum()))
    assert MM(n,int(R.T.sum()))==dim
    A=~R.any(0);B=~R.any(1)
    k=int((A^B).sum())
    # Probability that true source marks beat chance, randomize ties.
    acc=1-(bdtr((k-1)//2,k,.75) if k else 0.)
    if not k%2:acc-=.5*(bdtr(k//2,k,.75)-(bdtr(k//2-1,k,.75) if k else 0.))
    frame=dict(d=d,n=n,r=r,dim=dim,full=full,imb=int(A.sum()-B.sum()),bits=k,acc=float(acc))
    oracle=X[:,0]-X[:,None,0]
    w2=oracle**2-sum((x-x[:,None])**2 for x in X.T[1:])
    tau=np.sqrt(np.maximum(w2,0))/2
    yield dict(frame,kind='outer',test='all')
    for tag,x,boost in [('rest',.45,0),('move',.45,1),('lab',.36,1),('short',.25,0),('shortB',.25,1)]:
        M=mark(d,True,x,boost)
        past,fut=attach(P,M)
        inside=fut[:,0]&past[:,1]
        h=clock(R,inside)
        assert h==clock(R.T,inside)
        assert np.isclose(truth(M),x)
        yield dict(frame,kind='clock',test=tag,true=x,alt=truth(warp(M)),h=h,k=int(inside.sum()))

    def ruler(test,M,a,b):
        low,h,i,j,local=enclosing(S,H,K,a,b)
        table=tau[np.ix_(a,b)]
        assert table.min()>=truth(M)-1e-10
        return dict(frame,kind='ruler',test=test,true=truth(M),alt=truth(warp(M)),h=h,k=low,
                    local=local,ia=i,ib=j,oracle=float(table.min()),selected=float(tau[i,j]),
                    inner=bool(a[1:-1].any() and b[1:-1].any()),outside=(i==0 or j==n+1))
    stress=[] if d==2 else [('wide',2/3,0,0.),('edge',2/3,0,2/3)]
    for tag,x,boost,bias in [('rest',.45,0,0.),('move',.45,1,0.),('short',.25,0,0.),('shortB',.25,1,0.),*stress]:
        M=mark(d,False,x,boost,bias)
        past,fut=attach(X,M)
        row=ruler(tag,M,past.all(1),fut.all(1))
        if tag=='edge':assert row['oracle']>=5/6-1e-10
        yield row
    for _ in range(64):
        while True:
            i,j=rng.choice(n,2,replace=False)
            if not (R[i,j] or R[j,i]):break
        a=S[:,1+i]&S[:,1+j];b=S[1+i]&S[1+j]
        yield dict(ruler('pairs',P[[i,j]],a,b),xi=int(i),xj=int(j))

def collect():
    rows=[z for d in D for n in Ns for r in reps for z in record(d,n,r)]
    with open(sys.argv[1],'w') as f:
        for z in rows:print(json.dumps(z,sort_keys=True),file=f)
    return rows
if __name__=='__main__':
    collect()
