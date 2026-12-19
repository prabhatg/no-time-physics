"""Axial-gauge two-colour staggered chain on a frozen central cut."""
from curved import *
from itertools import combinations
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import eigsh
def setup(n):
    h=n//2
    masks=[sum(1<<i for i in t) for t in combinations(range(n),h)]
    index={x:j for j,x in enumerate(masks)};d=len(masks)
    bits=(np.array(masks)[:,None]>>np.arange(n))%2
    def hop(i,j):
        b=np.where((bits[:,i]==0)&(bits[:,j]==1))[0]
        a=[index[masks[k]^(1<<i)^(1<<j)] for k in b]
        signs=(-1.)**bits[b,min(i,j)+1:max(i,j)].sum(1)
        return coo_matrix((signs,(a,b)),shape=(d,d)).tocsr()
    u=np.repeat(bits,d,axis=0);v=np.tile(bits,(d,1))
    z=(u-v).cumsum(1)/2
    singles=(u!=v).cumsum(1)
    Cas=[];flip=0
    for j in range(n):
        for i in range(j):
            T=hop(i,j)
            op=kron(T,T.T,format='csr')
            flip=flip-op-op.T
        c=diags(z[:,j]**2+.5*singles[:,j],format='csr')+flip
        Cas.append(c)
    assert np.linalg.norm((Cas[0]@Cas[0]-.75*Cas[0]).data)<1e-12
    H=sum(hop(i,i+1) for i in range(n-1))
    H=H+H.T
    step=np.sqrt(2)/n
    H=-(kron(H,eye(d),format='csr')+kron(eye(d),H,format='csr'))/(2*step)
    # Reorder all up, all down into left-up left-down and right-up right-down.
    # The reordering sign is constant in each left occupation block.
    a,b=np.divmod(np.array(masks),2**h)
    ix=np.repeat(b,d)*2**h+np.tile(b,d)
    jx=np.repeat(a,d)*2**h+np.tile(a,d)
    sectors=(h+1)*u[:,:h].sum(1)+v[:,:h].sum(1)
    def entropy(x):
        S=0.
        for k in np.unique(sectors):
            R=sectors==k
            i,t=np.unique(ix[R],return_inverse=True);j,s=np.unique(jx[R],return_inverse=True)
            Y=np.zeros((len(i),len(j)));Y[t,s]=x[R]
            p=np.linalg.svd(Y,compute_uv=False)**2
            S-=xlogy(p,p).sum()
        return S
    def ground(F,v0):
        G=H if F is None else H+sum((step/2*f)*c for f,c in zip(F,Cas[:-1]))
        y,q=eigsh(G,k=1,which='SA',tol=1e-11,v0=v0)
        x=q[:,0]
        assert np.linalg.norm(G@x-y[0]*x)<1e-7
        assert np.linalg.norm(Cas[-1]@x)<1e-7
        return x,[y[0],entropy(x),x@(Cas[h-1]@x)]
    # Tune start only by a convenient nonzero vector with free-ground overlap.
    v0=np.ones(d*d)/d
    x,base=ground(None,v0)
    modes=np.sqrt(2/(n+1))*np.sin(np.pi*np.outer(np.arange(1,h+1),np.arange(1,h+1))/(n+1))
    p=np.linalg.eigvalsh(modes@modes.T).clip(0,1)
    assert abs(base[1]+2*(xlogy(p,p)+xlogy(1-p,1-p)).sum())<1e-8
    result=[base]
    t=np.arange(1,n)/n
    for a,k in profiles:
        for s in [1,-1]:
            if not a and s==-1:continue
            result.append(ground(profile(t,1-t,a,k,s),x)[1])
    return np.array(result)
sizes=np.array([4,6,8,10])
A=[]
for n in sizes:
    result=setup(n);A.append(result)
    print('sites, free entropy, gauged range, free and flat gauged central Casimir',n,fmt([result[0,1],result[1:,1].min(),result[1:,1].max(),result[0,2],result[1,2]]),flush=True)
A=np.array(A);save('color.dat',A.reshape(-1,3))
X=np.c_[np.ones(4),np.log(sizes)/6,(-1.)**(sizes//2)/sizes]
for x in [X,X[:,:2]]:
    b=np.linalg.lstsq(x,A[:,:,1],rcond=None)[0]
    print('columns, free and nine c',x.shape[1],fmt(b[1]))
