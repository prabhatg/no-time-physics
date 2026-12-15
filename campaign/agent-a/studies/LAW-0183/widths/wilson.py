"""Physical time correlators at common momenta on a grounded slab."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg.lapack import zgetrf,zgetri
from functools import lru_cache
from pathlib import Path
import sys
I=np.eye(2)
X=np.array([[0.,1],[1.,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1])
gamma=[np.kron(X,M) for M in (X,Y,Z)]+[np.kron(Z,I)]
gt=gamma[3].diagonal()
@lru_cache(None)
def structure(W,L,T):
    assert L%2==T%2==0
    V=(W-1)*T*L*L
    t,z,y,x=np.indices((T,L,L,W-1)).reshape(4,V)
    ids=np.arange(V)
    parity=(x+y+z+t)%2
    sites=ids[parity==0]
    odd=ids[parity==1]
    pe=np.concatenate([sites,odd])
    loc=np.argsort(pe)
    edge=[]
    for d,(u,D,s) in enumerate(zip([x,y,z,t],[W-1,L,L,T],[1,W-1,L*(W-1),L*L*(W-1)])):
        src=ids[u<D-1] if d==0 else ids
        dst=src+np.where(u[src]==D-1,1-D,1)*s
        mask=1-2*((u[src]==T-1)&(d==3))
        edge.append((src,dst,mask))
    return loc,edge
def matrix(A,W,angle=None):
    T,L=A.shape[:2]
    loc,edge=structure(W,L,T)
    V=len(loc)
    data=[];rows=[];cols=[]
    for i,(s,t,sgn) in enumerate(edge):
        phase=A[...,1:].reshape(V,3)[s,i-1] if i else np.zeros(len(s))
        if angle is not None:phase=phase+angle[s]-angle[t]
        for a,b,v in [(s,t,sgn*np.exp(1j*phase)),(t,s,sgn*np.exp(-1j*phase))]:
            P=-(np.eye(4)-(1 if a is s else -1)*gamma[i])/2
            u,w=np.nonzero(P)
            rows.append((4*loc[a,None]+u).ravel())
            cols.append((4*loc[b,None]+w).ravel())
            data.append((v[:,None]*P[u,w]).ravel())
    H=coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(4*V,)*2).tocsr()
    return H
def invert(A,W,m=.1,angle=None):
    H=matrix(A,W,angle)
    n=H.shape[0]//2
    B=H[:n,n:];C=H[n:,:n]
    M=(4+m)
    S=(-C@B/M).toarray(order='F')
    S[np.diag_indices(n)]+=M
    lu,piv,err=zgetrf(S,overwrite_a=True)
    assert err==0
    z=lu.diagonal()
    logw=n*np.log(M)+np.log(abs(z)).sum()
    assert abs(np.exp(1j*np.angle(z).sum())*(-1)**int((piv!=np.arange(n)).sum())-1)<1.e-8
    inv,err=zgetri(lu,piv,lwork=64*n,overwrite_lu=True)
    assert err==0
    loc=structure(W,A.shape[1],A.shape[0])[0][W//2-1::W-1]
    idx=((4*loc[:,None]+np.arange(4))).ravel()
    e=idx[idx<n];o=idx[idx>=n]-n
    # restrict both endpoints to the central matter plane
    top=-B[e]@inv/M
    ee=-(C[:,e].T@top.T).T/M
    ee[np.diag_indices(len(e))]+=1/M
    oe=-(C[:,e].T@inv.T[:,o]).T/M
    G=np.block([[ee,top[:,o]],[oe,inv[np.ix_(o,o)]]])
    q=np.argsort(np.argsort(idx))
    return logw,G[np.ix_(q,q)]
def stars():
    return [[(0,0)],[(1,0),(-1,0),(0,1),(0,-1)],[(a,b) for a in (-1,1) for b in (-1,1)],[(2,0),(-2,0),(0,2),(0,-2)]]
def gauge(A):
    phi=A[...,0]
    T,L=phi.shape[:2]
    F=np.fft.fft2(np.stack([np.sin(np.roll(phi,-1,axis=i)-phi) for i in (2,1)]))/L
    out=[]
    for star in stars()[1:]:
        rows=[]
        for y,z in star:
            u=np.exp(2j*np.pi*np.array([y,z])/L)-1
            h=u.conj()@F[:,:,z,y]/np.linalg.norm(u)
            rows.append(np.fft.ifft(abs(np.fft.fft(h))**2).real/T)
        out.extend(np.mean(rows,axis=0)[:T//2+1])
    return out
def matter(A,G,right=False):
    T,L=A.shape[:2]
    N=L*L
    # spin trace of gamma_time G, where P+ and P- have opposite signs
    R=sum(gt[i]*G[i::4,i::4] for i in range(4))
    if right:
        w=np.exp(-1j*A[...,0].ravel())
        R*=w[:,None]*w.conj()
    R=R.reshape(T,N,T,N).transpose(0,2,1,3)
    z,y=np.indices((L,L)).reshape(2,N)
    out=[]
    j=np.arange(T)
    for star in stars():
        D=sum(np.cos(2*np.pi*((a*y+b*z)[:,None]-(a*y+b*z)[None,:])/L) for a,b in star)/(N*len(star))
        M=np.einsum('abij,ij->ab',R,D)
        v=np.array([np.mean(M[(j+h)%T,j]*(1-2*(j+h>=T))) for h in range(T)])
        out.extend(((v.real+np.roll(v.real[::-1],1))/2)[1:T//2+1])
    return out
def check():
    for W,L,T in [(2,4,6),(4,4,4)]:
        rng=np.random.default_rng(182)
        A=rng.normal(size=(T,L,L,3*W-2))
        V=T*L*L*(W-1)
        ang=rng.normal(size=V)
        H=matrix(A,W).toarray()+4.1*np.eye(4*V)
        logw,G=invert(A,W)
        loc=structure(W,L,T)[0][W//2-1::W-1]
        k=(4*loc[:,None]+np.arange(4)).ravel()
        assert abs(np.linalg.slogdet(H)[1]-logw)<1e-9
        assert np.max(abs(np.linalg.inv(H)[np.ix_(k,k)]-G))<1e-10
        logb,R=invert(A,W,angle=ang)
        u=np.repeat(np.exp(1j*ang[W//2-1::W-1]),4)
        assert abs(logb-logw)<1e-9 and np.max(abs(R-u[:,None]*G*u.conj()))<1e-10
        print('dense and gauge test',W,L,T,'pass')
def neutral(A,G):
    T,L=A.shape[:2]
    # gamma_5 hermiticity gives connected pseudoscalar norm.
    H=abs(G)**2
    v=H.reshape(T,4*L*L,T,4*L*L).sum(axis=(1,3))
    return [np.roll(v,-h,axis=0).trace()/(T*L**2) for h in range(T//2+1)]

if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        base,tag=sys.argv[1:3]
        W,L,h=map(int,tag)
        data=np.fromfile(Path(base)/(tag+'.bin')).reshape(64,12,L,L,3*W-2)
        for j,A in enumerate(data):
            w,G=invert(A,W)
            row=[w,*gauge(A),*matter(A,G),*matter(A,G,True),*neutral(A,G)]
            print(tag,j,*('%.12g'%v for v in row),flush=True)
