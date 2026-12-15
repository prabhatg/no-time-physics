"""A single two-component Schur inverse determines the full W=2 determinant and both propagators."""
from wilson import X,Y,Z,stars,gauge,matter,invert,np,sys,Path,zgetrf,zgetri,coo_matrix
from functools import lru_cache
@lru_cache(None)
def setup(T,L):
    V=T*L*L
    j=np.arange(V)
    coords=np.indices((T,L,L)).reshape(3,-1)[::-1]
    perm=np.argsort(np.argsort(coords.sum(0)%2,kind='stable'))
    rs=[];cs=[];ws=[];links=[]
    for i,(g,x,s,n) in enumerate(zip((X,Y,Z),coords,[1,L,L*L],[L,L,T])):
        end=j+s*(1-n*(x==n-1))
        for sig in (1,-1):
            a,b=(j,end) if sig==1 else (end,j)
            h=(g*sig-np.eye(2))/2
            u,v=np.nonzero(h)
            rs.append((2*perm[a,None]+u).ravel())
            cs.append((2*perm[b,None]+v).ravel())
            ws.append(((1-2*((i==2)&(x[:,None]==T-1)))*h[u,v]).ravel())
            links.append(np.repeat(3*j+i+int(sig<0)*3*V,len(u)))
    return perm,*map(np.concatenate,(rs,cs,ws,links))
def half(A):
    T,L=A.shape[:2]; V=T*L*L
    perm,r,c,s,e=setup(T,L)
    a=A[...,1:].ravel()
    D=coo_matrix((s*np.exp(1j*np.r_[a,-a])[e],(r,c)),shape=(2*V,2*V)).tocsr()
    B,C=D[:V,V:],D[V:,:V]
    m=4.1
    S=(-C@B/m).toarray(order='F')
    S[np.diag_indices(V)]+=m
    lu,piv,err=zgetrf(S,overwrite_a=True)
    assert not err
    logD=2*(V*np.log(m)+np.log(abs(lu.diagonal())).sum())
    G,err=zgetri(lu,piv,lwork=64*V,overwrite_lu=True)
    assert not err
    R=np.empty((V,V),complex)
    def diff(M):return M[::2,::2]-M[1::2,1::2]
    n=V//2
    R[n:,n:]=diff(G)
    lower=-(C.T@G.T).T/m
    R[n:,:n]=diff(lower)
    R[:n,n:]=diff(-(B@G)/m)
    R[:n,:n]=diff(-(B@lower)/m)
    R=R[perm[:,None],perm]
    return logD,R-R.conj().T
def charge(A,R,right=False):
    T,L=A.shape[:2];N=L*L
    if right:
        w=np.exp(-1j*A[...,0].ravel())
        R=R*w[:,None]*w.conj()
    R=R.real.reshape(T,N,T,N).transpose(0,2,1,3)
    z,y=np.indices((L,L)).reshape(2,N)
    out=[]
    j=np.arange(T)
    for star in stars():
        D=sum(np.cos(2*np.pi*((a*y+b*z)[:,None]-(a*y+b*z)[None,:])/L) for a,b in star)/(N*len(star))
        M=np.einsum('abij,ij->ab',R,D)
        v=np.array([np.mean(M[(j+h)%T,j]*(1-2*(j+h>=T))) for h in range(T)])
        assert abs(v[1:]-v[:0:-1]).max()<1e-11
        out.extend(v[1:T//2+1])
    return out
def matrix(A):
    T,L=A.shape[:2]
    phi=A[...,0]
    delta=np.stack([np.roll(phi,-1,axis=i)-phi for i in (2,1)])
    F=np.fft.fft2(np.stack([np.sin(delta),np.sin(2*delta)/2]))/L
    out=[]
    for star in stars()[1:]:
        rows=[]
        for y,z in star:
            u=np.exp(2j*np.pi*np.array([y,z])/L)-1
            h=u.conj()@F[:,:,:,z,y]/np.linalg.norm(u)
            B=np.fft.fft(h)
            Z=np.fft.ifft(B[:,None]*B[None,:].conj()).real/T
            rows.append(np.column_stack((Z[0,0],.5*(Z[0,1]+Z[1,0]),Z[1,1]))[:T//2+1].ravel())
        out.extend(np.mean(rows,axis=0))
    assert abs(np.array(out)[::3]-gauge(A)).max()<1e-11
    return out
def compare(A):
    d,R=half(A)
    f,G=invert(A,2)
    assert abs(d-f)<1e-8
    for i in [False,True]:
        assert abs(np.array(matter(A,G,i))-charge(A,R,i)).max()<1e-10
if __name__=='__main__':
    if len(sys.argv)==1:
        for n in [4,6]:
            compare(np.random.default_rng(183+n).normal(size=(n,4,4,4)))
        print('Wilson inverse and determinant checks passed')
    else:
        path=Path(sys.argv[1])
        k=int(sys.argv[2]); hot=k//2
        data=np.fromfile(path/f'{hot}.bin').reshape(128,24,6,6,4)
        for j in range(k%2*64,(k%2+1)*64):
            A=data[j]
            d,R=half(A)
            print(hot,j,*('%.11g'%x for x in [d,*matrix(A),*charge(A,R),*charge(A,R,True)]))
