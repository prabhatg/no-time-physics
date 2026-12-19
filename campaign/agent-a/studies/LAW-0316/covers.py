"""All-cover Hamiltonian. Rows of flux configurations solve Gauss exactly."""
from model import np,log,product,lru_cache
from itertools import permutations
from scipy.linalg import eigh,expm
from scipy.sparse.linalg import eigsh
from scipy.sparse import coo_matrix,diags
def order(v):
    v=np.array(v)
    C=np.triu(v[:,None]<v[None,:],1).astype(int)
    D=(C>0)&(C@C==0)
    h=[0];paths=[(0,)]
    for j in range(1,len(v)):
        i=max(np.flatnonzero(D[:,j]),key=lambda i:h[i])
        paths.append(paths[i]+(j,));h.append(1+h[i])
    u,w=np.where(C)
    h=np.array(h)
    assert (h[u]<h[w]).all()
    return h,list(zip(*np.where(D))),paths[-1]
def build(v,cut=1,physical=None):
    h,edges,path=order(v)
    m=len(edges);n=len(h);sea=(h%2==0).astype(int)
    D=np.zeros((n,m),int)
    for j,(u,w) in enumerate(edges):
        D[u,j]=1;D[w,j]=-1
    # Enumerate all flux words, retain exactly one matter configuration per valid word.
    assert (2*cut+1)**m<3000000
    z=np.arange((2*cut+1)**m)
    steps=(2*cut+1)**np.arange(m)
    L=(z[:,None]//steps)%(2*cut+1)-cut
    if physical is not None:L=L-np.asarray(physical,dtype=int)
    N=sea+L@D.T
    mask=np.all((N==0)|(N==1),axis=1)
    N,L,z=N[mask],L[mask],z[mask]
    assert np.all(N.sum(1)==sum(sea))
    table={i:j for j,i in enumerate(z)}
    gates=[]
    for j,(u,w) in enumerate(edges):
        rows=[];cols=[];signs=[]
        for i in np.flatnonzero((N[:,u]==1)&(N[:,w]==0)&(L[:,j]+(0 if physical is None else physical[j])>-cut)):
            k=table[z[i]-steps[j]]
            assert (N[k]-N[i]==-D[:,j]).all()
            signs.append((-1)**int(N[i,u+1:w].sum()))
            rows.append(i);cols.append(k)
        X=coo_matrix((signs,(rows,cols)),shape=(len(z),len(z)),dtype=float).tocsr()
        gates.append(X+X.T)
    vac=np.flatnonzero((L==0).all(1))[0]
    return h,edges,path,N,L,sea,gates,vac
def flux(edges,path):
    F=np.zeros(len(edges))
    for i,j in zip(path,path[1:]):
        F[edges.index((min(i,j),max(i,j)))]=np.sign(j-i)
    return F
def generate(host,a,q,path=None):
    h,edges,default,N,L,sea,gates,vac=host
    F=flux(edges,default if path is None else path)
    E=L+q*F
    wall=abs(N-sea).sum(1)
    V=a/2*(E**2).sum(1)+wall
    return diags(V)-sum(gates)/(2*a),E@F/(F@F),wall,V,F
def ground(H):
    if len(H.data)==0:return 0.,np.ones(H.shape[0])/np.sqrt(H.shape[0])
    if H.shape[0]<180:
        h,X=eigh(H.toarray(),driver='evd')
    else:
        h,X=eigsh(H,k=1,which='SA',tol=1e-12,v0=np.random.default_rng(316).normal(size=H.shape[0]))
    assert np.linalg.norm(H@X[:,0]-h[0]*X[:,0])<1e-8
    return h[0],X[:,0]
@lru_cache(None)
def series(v,a,cut=1):
    host=build(v,cut)
    h,edges,path,N,L,sea,gates,vac=host
    out=[h[-1],len(edges),len(N),sum(h[j]-h[i]>1 for i,j in edges),sum(h[i]%2==h[j]%2 for i,j in edges)]
    for q in [0,.25,.5,1]:
        H,e,m,_,_=generate(host,a,q)
        y,x=ground(H)
        p=x*x
        if q==0:y0=y
        else:out.extend([y-y0,e@p,m@p])
    return np.array(out)
def ranks(X):
    return tuple([0,*list(1+X[X[:,0].argsort(),1].argsort().argsort()),5])
def labs():
    rng=np.random.default_rng(31670)
    for a in [1,2,3]:
        ref=[]
        for v in permutations(range(1,5)):
            row=series((0,*v,5),a)
            log('exact',a,''.join(map(str,v)),*row)
            ref.append(row)
        ref=np.array(ref);log('law',a,*ref.mean(0))
        for k in sorted(set(ref[:,0])):
            r=ref[ref[:,0]==k]
            log('layer hops a multiplicity E1 flux wall spreadE',k,a,len(r),*r[:,-3:].mean(0),np.ptp(r[:,-3]))
        for b in [1,4,16]:
            w=[]
            for i in range(128):
                X=rng.random((4,2))*np.array([b,1/b])*np.sqrt(8)*a
                v=ranks(X)
                assert ranks(X*[16,1/16])==v
                w.append(series(v,a))
                log('draw',a,b,i,''.join(map(str,v[1:-1])))
            w=np.array(w);mu=w.mean(0);se=w.std(axis=0,ddof=1)/np.sqrt(len(w))
            if b==1:y,z=mu,se
            d=(mu-y)/np.maximum(1e-12,np.hypot(z,se))
            log('means',a,b,*mu);log('SE',a,b,*se)
            log('boost maximum',a,b,max(abs(d)),np.sum(abs(mu-y)>6*np.hypot(z,se)+1e-8))
    for v in [(0,2,1,3),(0,1,2,3),(0,1,3,2,4),(0,2,3,1,4)]:
        for a in [1,2,3]:
            for c in [1,2]:
                x=series(v,a,c)
                log('cut',str(v),a,c,*x)
if __name__=='__main__':labs()
