"""Retarded SU(2) conditional link law. No coordinates in its construction."""
from shared import get
from common import diamonds
import numpy as np
from scipy.special import iv
B=2.
a=iv(2,B)/iv(1,B)
var=1-3*a/B-a*a
def mul(p,q):
    w,x,y,z=p.T
    u,i,j,k=q.T
    return np.column_stack((w*u-x*i-y*j-z*k,w*i+u*x+y*k-z*j,
                             w*j+u*y+z*i-x*k,w*k+u*z+x*j-y*i))
def inv(p):
    return p*np.array([1.,-1.,-1.,-1.])
def prod(p,q):
    w,x,y,z=p
    u,i,j,k=q
    return (w*u-x*i-y*j-z*k,w*i+u*x+y*k-z*j,
            w*j+u*y+z*i-x*k,w*k+u*z+x*j-y*i)
def conj(p):
    w,x,y,z=p
    return w,-x,-y,-z
def haar(rng,n):
    t=rng.normal(size=(n,4))
    return t/np.linalg.norm(t,axis=1,keepdims=True)
def wilson(rng,n):
    result=[]
    while n:
        t=haar(rng,5*n+40)
        h=t[np.log(rng.random(len(t)))<B*(t[:,0]-1)][:n]
        result.append(h);n-=len(h)
    return np.vstack(result) if result else np.empty((0,4))
def torus(rng,H):
    J=np.zeros_like(H)
    J[:,0]=H[:,0]
    J[:,1]=rng.choice([-1.,1.],len(H))*np.sqrt(np.maximum(0.,1-H[:,0]**2))
    return J
def frame(U,G,E):
    return mul(mul(G[E[:,0]],U),inv(G[E[:,1]]))
def build(R,rng):
    E,F,sizes=diamonds(R)
    # F contains [x->a,a->y,x->b,b->y]. Target a->y is processed second.
    rank=rng.random(len(E));flip=rank[F[:,1]]<rank[F[:,3]]
    F[flip]=F[flip][:,[2,3,0,1]]
    picks=rng.random(len(F))
    def choose(mask):
        idx=np.where(mask)[0]
        ix=idx[np.lexsort((picks[idx],F[idx,1]))]
        sel=np.zeros(len(F),bool)
        sel[ix[np.unique(F[ix,1],return_index=True)[1]]]=True
        return sel
    sel=choose(sizes>=2)
    small=choose(sizes==2)
    H=haar(rng,len(E))
    H[F[sel,1]]=wilson(rng,sel.sum())
    idx=np.lexsort((rank,E[:,1]))
    seq=np.argsort(idx)
    assert np.all(seq[F[sel,1],None]>seq[F[sel][:,[0,2,3]]])
    S=F[sel][np.argsort(seq[F[sel,1]])]
    return E,F,sizes,sel,small,S,H
def evolve(S,H,pulse=None):
    L=list(map(tuple,H))
    for i,j,k,l in S:
        L[j]=prod(prod(conj(L[i]),L[k]),prod(L[l],L[j]))
        if j==pulse:L[j]=tuple(-t for t in L[j])
    return np.asarray(L)
def loops(U,F):
    i,j,k,l=F.T
    return mul(inv(mul(U[i],U[j])),mul(U[k],U[l]))
def nested(U,S):
    # Later selected face has i or k equal to the earlier generated edge.
    # Replace that shared link with the earlier complementary route.
    first=np.full(len(U),-1,int)
    first[S[:,1]]=np.arange(len(S))
    out=[]
    for side in [0,2]:
        ii=first[S[:,side]]
        i,j,k,l=S[ii>=0].T
        r,e,s,t=S[ii[ii>=0]].T
        Q=mul(inv(U[r]),mul(U[s],U[t]))
        left=mul(Q if side==0 else U[i],U[j])
        right=mul(Q if side==2 else U[k],U[l])
        out.append(mul(inv(left),right)[:,0])
    return np.concatenate(out)
def pairidx(h):
    # All different pairs of innovations with a common head.
    p=np.argsort(h);_,counts=np.unique(h,return_counts=True)
    block=np.cumsum(counts)-counts
    i,j=np.triu_indices(counts.max(initial=0),1)
    r,k=np.where(counts[:,None]>j)
    return p[block[r]+i[k]],p[block[r]+j[k]]
def comm(A,i,j):
    # Half-trace deficit of group commutator.
    P=mul(A[i],A[j]);Q=mul(A[j],A[i])
    return 1-mul(P,inv(Q))[:,0]
def summary(d,n,r):
    rng=np.random.default_rng([1885,d,n,r])
    X,R=get(d,n,r)
    E,F,sizes,sel,small,S,H=build(R,rng)
    head=E[:,1];tail=E[:,0];targets=S[:,1]
    fhead=head[F[:,1]];ftail=tail[F[:,0]]
    chosen=np.zeros(len(E),bool);chosen[targets]=True
    U=evolve(S,H);V=evolve(S,torus(rng,H))
    G=haar(rng,n)
    # Root links transform on both ends. Innovations transform at the head.
    H2=frame(H,G,E)
    H2[chosen]=mul(mul(G[head[chosen]],H[chosen]),inv(G[head[chosen]]))
    U2=evolve(S,H2)
    near=lambda P,Q:np.max(abs(P-Q),initial=0.)<2e-10
    assert near(U2,frame(U,G,E))
    W=loops(U,F);A=loops(U,S);Ar=loops(frame(V,G,E),S)
    assert near(A,inv(H[targets])) and near(A[:,0],Ar[:,0])
    assert near(loops(U2,F)[:,0],W[:,0])
    assert near(loops(-U,F),W)
    I,J=pairidx(head[targets]);D=comm(A,I,J);Dr=comm(Ar,I,J)
    assert near(Dr,0.) and near(D,comm(loops(U2,S),I,J))
    direct=2*((A[I,1:]**2).sum(1)*(A[J,1:]**2).sum(1)-(A[I,1:]*A[J,1:]).sum(1)**2)
    assert near(D,direct)
    two=nested(U,S);rival=nested(V,S)
    # A shared center flip is propagated by replaying the same innovations.
    depth=np.zeros(n,int)
    for j in range(n):depth[j]=1+depth[R[:,j]].max(initial=0)
    source=targets[np.lexsort((rng.random(len(targets)),depth[head[targets]]))[0]] if len(targets) else -1
    pulse=np.zeros(14)
    if source>=0:
        Z=evolve(S,H,pulse=source)
        y=head[source];flip=(Z*U).sum(1)<0
        assert near(Z,U*np.where(flip[:,None],-1,1))
        faces=(flip[F].sum(1)%2==1)
        W2=loops(Z,F)[:,0]
        assert near(W2,W[:,0]*np.where(faces,-1,1))
        assert faces[sel].sum()==1
        strict=R[y,fhead];remote=~(strict|(fhead==y))
        assert not faces[remote].any()
        assert not flip[~(R[y,head]|(head==y))].any()
        inside=R[y,ftail]
        child=R[y,fhead]&~np.any(F==source,axis=1)
        pulse=[1,flip.sum(),faces.sum(),strict.sum(),(faces&strict).sum(),
               inside.sum(),(faces&inside).sum(),remote.sum(),(faces&remote).sum(),
               child.sum(),(faces&child).sum(),int((faces&strict).any()),
               int((faces&inside).any()),int((faces&child).any())]
    # Independent external scoring. No insertion into the law.
    dt=X[head,0]-X[tail,0]
    dx=np.linalg.norm(X[head,1:]-X[tail,1:],axis=1)
    dtf=X[fhead,0]-X[ftail,0]
    dxf=np.linalg.norm(X[fhead,1:]-X[ftail,1:],axis=1)
    long=lambda x:(x>.5).sum()
    return [len(E),len(F),len(S),small.sum(),len(E)-len(S),len(F)-len(S),
            long(dt),long(dx),long(dtf[sel]),long(dxf[sel]),(sizes[sel]==2).sum(),
            A[:,0].sum(),(A[:,0]**2).sum(),len(I),D.sum(),abs(Dr).sum(),
            len(two),two.sum(),rival.sum(),W[~sel,0].sum(),*pulse]
if __name__=='__main__':
    print('d n r edges faces selected small roots unusedFaces longT longX longFT longFX minimalSelected sumW sumW2 pairs sumD absDr double sumOuter sumOuterRival sumDiscarded pulse flippedLinks flippedFaces strict flippedStrict inside flippedInside remote flippedRemote sansEdge flippedSansEdge hitStrict hitInside hitSansEdge')
    for d in [2,4]:
        for n in [128,256,512]:
            for r in range(12):
                print(d,n,r,*['%.11g'%s for s in summary(d,n,r)],flush=True)
