from field import *
from scipy.sparse import csr_matrix,eye
from scipy.linalg import eigh
def test(n,rng):
    X=np.indices((n,)*3).reshape(3,-1).T;size=n**3
    z=(X[:,None]+D)%n
    ids=np.ravel_multi_index(z.transpose(2,0,1),(n,)*3)
    p=rng.permutation(size);q=rng.permutation(size)
    # Only the shuffled bipartite cover relation is used until validation.
    C=csr_matrix((np.ones(ids.size),(np.repeat(p,7),q[ids].ravel())),shape=(size,size))
    W=C@C.T
    A=(W==2).astype(float)
    assert (np.array(A.sum(1))==18).all()
    L=(A.multiply(A@A)==8).astype(float)
    cycles=(W@C).multiply(C)-13*C
    match=(cycles==6).astype(float)
    assert (np.asarray(match.sum(1))==1).all()
    assert (C@match.T-eye(size)-L).nnz==0
    assert (np.array(L.sum(1))==6).all()
    assert (match[p,q].A1==1).all()
    print('order',n,'candidate edges unique edges self links',A.nnz//2,L.nnz//2,match.nnz)
    h=.4;m=.001
    K=(6+m*m)*eye(size)-L
    # Local update and half-time energy balance from the recovered graph
    x=rng.normal(size=size);y=rng.normal(size=size)
    pm=2*x-y-h*h*(K@x);v=(pm-y)/(2*h)
    def Ehalf(r,s):
        edge=L@(r*s)+6*r*s-r*(L@s)-s*(L@r)
        return .5*((s-r)/h)**2+m*m*r*s/2+edge/4
    rate=(Ehalf(x,pm)-Ehalf(y,x))/h
    influx=(v*(L@x-6*x)+L@(v*x)-x*(L@v))/2
    assert abs(rate-influx).max()<1e-10 and abs(rate.sum())<1e-9
    shadow=(v@v+x@(K@x)-h*h/4*np.linalg.norm(K@x)**2)/2
    assert abs(Ehalf(x,pm).sum()-shadow)<1e-9
    # Independent stencil on squared field
    U=((x-y)**2+(pm-x)**2)/(2*h*h)
    G=(L@(x*x)-2*x*(L@x)+6*x*x)/2
    box=L@(x*x)-6*x*x-(pm*pm+y*y-2*x*x)/(h*h)
    assert abs(box-2*(G-U+m*m*x*x)).max()<1e-10
    # Sharp support of an initial kick
    a=np.zeros(size);b=a.copy();b[p[0]]=h
    d=np.abs(X);dist=np.minimum(d,n-d).sum(1)
    for t in range(1,n):
        assert not np.any(b[p][dist>=t])
        assert np.any(b[p][dist==t-1])
        a,b=b,2*b-a-h*h*(K@b)
    if n<=10:
        # Evaluate a triangle from matrices on the permuted slice.
        e,P0=eigh(K.toarray())
        om=np.sqrt(e*(1-h*h*e/4))
        Q=(P0/(2*om))@P0.T;V=(P0*(om/2))@P0.T
        f=Field(n,h,m);R=f.R(0);pts=shape(2,'eq')
        indices=[p[ids[np.ravel_multi_index(tuple(i),(n,)*3)]] for i in pts]
        blocks=[]
        for i,j in zip(indices,indices[1:]+indices[:1]):
            M=np.zeros((8,8));M[:7,:7]=Q[np.ix_(i,j)];M[7,7]=V[i[0],j[0]]
            blocks.append(M)
        prod=np.prod([2*np.trace(R@H@R@H.T) for H in blocks])
        z=8*np.trace(R@blocks[0]@R@blocks[1]@R@blocks[2])/np.sqrt(prod)
        assert abs(z-results(f,pts)[0])<1e-7
        print('direct shuffled ratio, fft',z,results(f,pts)[0])
if __name__=='__main__':
    rng=np.random.default_rng(33009)
    for n in (6,8,10):test(n,rng)
