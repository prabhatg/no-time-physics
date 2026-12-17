"""Enumerate every fine path and every corner on a small periodic lattice."""
from spectrum import *
from itertools import product, permutations
from math import factorial
from scipy.sparse import csr_matrix
rng=np.random.default_rng(189091)
shape=np.array([2,2,2,4]);fine=2*shape
N=int(shape.prod());V=int(fine.prod())
X=np.indices(shape).reshape(4,-1)
XF=np.indices(fine).reshape(4,-1)
unit=np.eye(4,dtype=int)
at=lambda P:np.ravel_multi_index(tuple(P),fine,mode='wrap')
c=at(2*X);plus=np.array([at(XF+d[:,None]) for d in unit])
def adj(M):return M.conj().swapaxes(-1,-2)
def blocks(M,n):return M.reshape(N,n,N,n).transpose(0,2,1,3)
def norm(M):return np.max(abs(M))
def haar(n,dims):
    a=rng.normal(size=(*dims,n,n))+1j*rng.normal(size=(*dims,n,n))
    q,r=np.linalg.qr(a)
    z=np.diagonal(r,axis1=-2,axis2=-1)
    q=q*(z/abs(z))[...,None,:]
    if n>1:q[...,0]*=np.linalg.det(q).conj()[...,None]
    return q
def background(tag):
    if tag=='flat':return np.full((4,V,1,1),1j)
    if tag=='pi':
        # pi flux through all fine plaquettes, common -1 coarse links
        return (1j*np.array([(-1.)**(XF[:i].sum(0)) for i in range(4)]))[:,:,None,None]
    if tag.startswith('random'):return haar(int(tag[-1]),(4,V))
    sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    if tag=='tetra':
        vec=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
    else:
        c=(1 if tag=='plus' else -1)/3
        vec=np.linalg.cholesky((1-c)*np.eye(3)+c*np.ones((3,3)))
    links=1j*np.einsum('ij,jkl->ikl',vec,sigma)
    if len(links)==3:links=np.concatenate([links,np.eye(2)[None,:,:]])
    return np.repeat(links[:,None],V,axis=1)
def features(U):
    n=len(U[0,0]);values=[];rows=[];cols=[]
    for z in product((-1,0,1),repeat=4):
        axes=np.flatnonzero(z);k=len(axes)
        W=np.zeros((N,n,n),complex)
        for path in permutations(axes):
            y=c;A=np.broadcast_to(np.eye(n),(N,n,n))
            for j in path:
                if z[j]>0:
                    A=adj(U[j,y])@A
                    y=plus[j,y]
                else:
                    y=at(XF[:,y]-unit[j,:,None])
                    A=U[j,y]@A
            W+=A
        values.append(W*sqrt(2**k/81)/(2**k*factorial(k)))
        rows.append(y);cols.append(np.arange(N))
    r=np.asarray(rows)[:,:,None,None]*n+np.arange(n)[None,None,:,None]
    s=np.asarray(cols)[:,:,None,None]*n+np.arange(n)[None,None,None,:]
    r,s=np.broadcast_arrays(r,s)
    return csr_matrix((np.array(values).ravel(),(r.ravel(),s.ravel())),shape=(n*V,n*N))
def construct(U):
    A=features(U)
    return (m*m+K)*np.eye(A.shape[1])-K*(A.conj().T@A).toarray()
def transport(U):
    n=U.shape[-1]
    W={}
    def T(M):return np.trace(M,axis1=-2,axis2=-1).real/n
    for i in range(4):
        for j in range(i):
            W[j,i]=U[j]@U[i,plus[j]]@adj(U[j,plus[i]])@adj(U[i])
    A,B=W[0,1],W[0,2]
    comm=1-T(A@B@adj(A)@adj(B))
    # double-winding word Pxy Pxz
    return np.array([T(P).mean() for P in W.values()]),comm.mean(),T(A@B).mean()
def audit(tag,U):
    n=len(U[0,0]);H=construct(U)
    assert norm(U@adj(U)-np.eye(n))<1e-11
    if n>1:assert norm(np.linalg.det(U)-1)<1e-11
    vals=np.linalg.eigvalsh(H);assert vals.min()>.01-1.e-10
    if tag in models:
        p=2*np.pi*X/shape[:,None];y=np.cos(p/2)**2
        r,s=models[tag]
        flat=m*m+K*(1-(poly(r,*y[:3])+2*y[3]*poly(s,*y[:3]))/81)
        assert norm(vals-np.sort(np.repeat(flat,n)))<1.e-10
        # The temporal link in the spatial +/- controls is already identity.
        signs=np.array([-1,-1,-1,1 if tag in ('plus','minus') else -1])
        fourier=np.exp(1j*X.T@p)/np.sqrt(N)
        signsX=np.prod(signs[:,None]**X,axis=0)
        T=signsX[:,None]*fourier
        assert norm(H-np.kron((T*flat)@adj(T),np.eye(n)))<1.e-10
        assert norm(U[:,c]@U[np.arange(4)[:,None],plus[:,c]]-signs[:,None,None,None]*np.eye(n))<1.e-10
    G=haar(n,(V,));J=construct(G@U@adj(G[plus]))
    assert norm(blocks(J,n)-G[c,None]@blocks(H,n)@adj(G[c])[None,:])<1.e-10
    fine,D,AB=transport(U)
    R,Dr,ABr=transport(G@U@adj(G[plus]))
    assert norm(fine-R)<1.e-10 and max(abs(D-Dr),abs(AB-ABr))<1e-10
    if tag=='tetra':assert norm(fine+7/9)<1e-10 and D>0.01
    if tag=='pi':assert norm(fine+1)<1e-10
    # positive determinant weights for two flavors
    cost=2*np.linalg.slogdet(H)[1]/N
    W=blocks(np.eye(n*N)-H/(K+m*m),n)
    F=blocks(np.linalg.inv(H),n)
    return fine,D,AB,cost,np.linalg.svd(F,compute_uv=False)[:,:,0],np.linalg.svd(W,compute_uv=False)[:,:,0],H
if __name__=='__main__':
    _,_,_,_,F0,W0,_=audit('identity',np.ones((4,V,1,1),complex))
    print('tag Pxy Pxz Pyz Pxt Pyt Pzt comm T(Pxy Pxz) gaugeCost/fineSite twoFlavorDet/coarseSite propagatorMaxRatio WmaxExcess')
    for tag in [*models,'random1','random2','random3']:
        U=background(tag)
        p,D,AB,cost,f,w,H=audit(tag,U)
        assert np.max(f/F0)<=1.00000001 and np.max(w-W0)<1.e-10
        print(tag,*['%.9g'%x for x in [*p,D,AB,2*sum(1-p),cost,np.max(f/F0),np.max(w-W0)]])
