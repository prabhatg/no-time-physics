from pulse import *
from common import intervals
def distance(P,R):
    t=P[:,0]
    D=(t[:,None]-t[None,:])**2
    for x in P[:,1:].T:D-=(x[:,None]-x[None,:])**2
    return np.where(R|R.T,D,0)
def bridge(T,r):
    z=np.bincount(T.x,minlength=T.n)
    size=np.cumsum(T.out[T.y].astype(int))
    if T.d==2:
        off=np.random.default_rng([1889001,T.d,T.n,r]).choice(T.bridges,size=min(512,T.bridges),replace=False)
    else:off=np.arange(T.bridges)
    a=np.searchsorted(size,off,side='right')
    b=np.empty_like(a)
    ix=off-(size[a]-T.out[T.y[a]]).astype(int)
    for y in np.unique(T.y[a]):
        mask=T.y[a]==y
        b[mask]=np.flatnonzero(T.R[y,T.x])[ix[mask]]
    assert T.R[T.y[a],T.x[b]].all()
    return a,b
def screen(T,D,a,b):
    L=T.L
    x=T.x;y=T.y;i,j=T.E[:,1][L[:,[0,2]]].T
    def dot(u,v):
        p,q=u;s,t=v
        return (D[p,t]+D[q,s]-D[p,s]-D[q,t])/2
    U=x[a],y[a];V=x[b],y[b];A=i[a],j[a];B=i[b],j[b]
    d=dot(U,U);e=dot(V,V);f=dot(U,V)
    h=dot(U,B);k=dot(V,B);l=dot(A,U);m=dot(A,V);p=dot(A,B)
    scale=D[x[a],y[b]]
    G=(d*e-f*f)*p-l*(e*h-f*k)-m*(d*k-f*h)
    S=G/(8*scale**3)
    return S
def score(d,n,r):
    P,R=get(d,n,r)
    T=Trial(P,R)
    T.L=diamonds(R)[1]
    a,b=bridge(T,r)
    H=intervals(R)
    H=np.where(R,(H+1.)**(2/d),0)
    exact=screen(T,distance(P,R),a,b)
    alt=screen(T,distance(boost(P),R),a,b)
    count=screen(T,H+H.T,a,b)
    assert np.allclose(exact,alt,atol=1e-11,rtol=0) and (abs(exact)<=1+1e-10).all()
    if d==2:assert (abs(exact)<1e-10).all()
    out=[d,n,r,len(a),*(np.sum(x*x) for x in (exact,count,exact-count)),np.sum(count*exact),
         sum(abs(count)>1),sum(abs(count)>1.e-12)]
    if d==4 and len(a)>0:
        J=T.C[[a[0],b[0]]].T.toarray()/2
        if T.modes:J=np.column_stack((J,T.slab))
        for S in (exact,count):
            V=sparse(b,a,np.clip(S,-1,1)*T.ca[a]*T.cb[b],T.p,T.p)
            for z in (T.z,0*T.z):
                B=T.C.multiply((np.cos(T.C@z)/T.norm)[:,None]).tocsr()
                def K(A):return B.T@(V@(B@A))
                A=J.copy();M=J
                for _ in range(T.n):
                    M=K(M)
                    if not M.any():break
                    A+=M
                else:raise AssertionError('cycle')
                Y=A+K(A)
                work=(J*Y).sum(0)
                assert min(work)>-1e-10 and norm(T.G.T@Y)<1e-9
                assert norm(work-(A*A-K(A)**2).sum(0))<1e-9
                s=np.zeros(3)
                if T.modes:s=np.linalg.svd(T.read.T@(Y-J)[:,2:],compute_uv=False)
                out.extend([J[:,1]@Y[:,0],*s])
    else:out.extend([0.]*16)
    return out
if __name__=='__main__':
    print('d n r tested exact2 count2 diff2 product clipped nonzero | exact then count x field then vacuum: pair s1 s2 s3')
    for d in D:
        for n in Ns:
            for r in reps:print(*('%.10g'%x for x in score(d,n,r)),flush=True)
