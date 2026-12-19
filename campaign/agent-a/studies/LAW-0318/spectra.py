"""Blind reconstruction from translates. Only direct() sees the hopping coefficients."""
from itertools import product
from functools import lru_cache
import numpy as np
from scipy.sparse import diags,coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from scipy.signal import fftconvolve

def geometry(d):
    if d==2:return np.array([[1,1],[-1,-1]]),np.array([1,-1])
    return np.eye(d,dtype=int)-np.roll(np.eye(d,dtype=int),1,axis=0),np.ones(d,int)

def source(d,sep):
    v=len(geometry(d)[0])
    return np.eye(v,dtype=int)[0]-np.eye(v,dtype=int)[sep]

def direct(d,N,R,m,sep,t=.5,g=.4):
    B,C=geometry(d)
    shape=(2*N+1,)*d
    E=np.indices(shape).reshape(d,-1).T-N
    diag=.5*R*np.sum(E**2,axis=1)+m*np.sum((E@B.T-source(d,sep))**2,axis=1)
    H=diags(diag,format='csr')
    for P,a in zip([*np.eye(d,dtype=int),C],[t]*d+[g]):
        y=E+P
        i=np.where(np.max(abs(y),axis=1)<=N)[0]
        j=np.ravel_multi_index((y[i]+N).T,shape)
        U=coo_matrix((np.full(len(i),-a),(i,j)),shape=H.shape).tocsr()
        H=H+U+U.T
    z,v=eigsh(H,k=4,which='SA',v0=np.random.default_rng(318).normal(size=len(E)),tol=1e-12)
    if d==2:
        u,W=eigh(H.toarray(),subset_by_index=[0,3])
        if t==g==0:
            print('zero-hopping sparse vs dense',sep,np.round(z,5),np.round(u,5))
            assert np.allclose(u,sorted(diag)[:4])
        else:assert max(abs(u-z))<1e-8
        z,v=u,W
    assert np.linalg.norm(H@v-v*z)<2e-8
    psi=v[:,0].reshape(shape)
    return z,psi,E,H

def basis(d,r):
    if r==0:return np.array([[0,0],[1,0],[0,1]])
    return np.array([p for p in product(range(-r,r+1),repeat=d) if sum(map(abs,p))<=r])

def gram(psi):
    d=psi.ndim
    # A single set of source-free equal-time observables. No charged data.
    a=fftconvolve(psi,np.flip(psi),mode='full')
    c=np.array(a.shape)//2
    def moments(P):
        ix=c+P[:,None]-P[None,:]
        assert np.all(ix>=0) and np.all(ix<np.array(a.shape))
        G=a[tuple(np.moveaxis(ix,-1,0))]
        return (G+G.T)/2
    return moments

def predict(G,P,R,m,sep):
    B,C=geometry(P.shape[1])
    Q=P@B.T-source(P.shape[1],sep)
    A=G*(R/2*(P@P.T)+m*(Q@Q.T))
    return eigh(A,G,eigvals_only=True,subset_by_index=[0,1]),A

def embed(psi,P,L):
    n=psi.shape[0]//2
    def translated(p):
        a=np.zeros((2*L+1,)*psi.ndim)
        a[tuple(slice(L-n+i,L+n+i+1) for i in p)]=psi
        return a.ravel()
    return np.stack([translated(p) for p in P],axis=1)

def test(d,N,R,m,sep,depth,full):
    z0,psi,_,_=direct(d,N,R,m,0)
    M=gram(psi)
    assert np.max(abs(psi-np.flip(psi)))<1e-9
    predictions=[]
    for r in range(int(d!=2),depth+1):
        P=basis(d,r)
        G=M(P)
        ev,A=predict(G,P,R,m,sep)
        predictions.append((ev[0],ev[1]-ev[0]))
        if r==0:
            assert abs(G[0,1]-G[0,2])<1e-9
            reduced=np.array([[2*m,0],[0,R/2]])
            g=np.array([[1,np.sqrt(2)*G[0,1]],[np.sqrt(2)*G[0,1],1+G[1,2]]])
            assert abs(eigh(reduced,g,eigvals_only=True)[0]-ev[0])<1e-9
    z,phi,E,H=direct(d,N,R,m,sep)
    U=z[0]-z0[0];gap=z[1]-z[0]
    field=phi.ravel()**2@E.sum(axis=1)
    if full:
        P=basis(d,1)
        _,A=predict(M(P),P,R,m,sep)
        _,_,_,H1=direct(d,N+1,R,m,sep)
        X=embed(psi,P,N+1)
        _,_,_,H0=direct(d,N+1,R,m,0)
        res=np.linalg.norm(H0@X[:,len(P)//2]-z0[0]*X[:,len(P)//2])
        err=np.max(abs(X.T@(H1@X-z0[0]*X)-A))
        assert err<1e-9+res
        print('residual identity_error %.4e %.4e'%(res,err))
    print('row',d,N,R,m,sep,*['%.10f'%a for a in [U,gap,field,*np.ravel(predictions)]])
    return np.array([U,gap,field]),np.array(predictions)
if __name__=='__main__':
    print('row d cutoff R m sep directU gap sumE then predicted (U,gap), two arms three shifts followed by radii 1..4, ring radii 1..3')
    errors=[];cut=[];score=[]
    for m in (1,2):
        for R in range(1,12,2):
            a,_=test(2,6,R,m,1,4,False)
            b,p=test(2,10,R,m,1,4,True)
            cut.append(abs(b-a));errors.append(p-b[:2])
            score.append([m,R,b[2],min(2*m,R/2),*p[:,0]])
            assert max(np.diff(p[1:,0]))<1e-9
    print('two-arm max refinement',np.max(cut,axis=0))
    print('two-arm max abs errors U gap by basis',np.max(np.abs(errors),axis=0))
    print('two-arm min U bias',min(np.array(errors)[:,:,0].ravel()))
    for sep in (1,2):
        a,_=test(4,3,1,.7,sep,3,False)
        b,p=test(4,4,1,.7,sep,3,True)
        print('ring refinement',abs(b-a))
    for t,g in [(0,0),(.5,.4),(-.5,.4)]:
        z0,psi,*_=direct(2,8,3,1,0,t,g)
        z,phi,*_=direct(2,8,3,1,1,t,g)
        print('control t g U',t,g,round(z[0]-z0[0],10))
    # Rival changes only the biased sector (kinetic polarization of the apparatus).
    for t in [0,.5,1]:
        u=direct(2,8,5,1,1,t)[0][0]-direct(2,8,5,1,0)[0][0]
        print('identical vacuum source hop',t,'U',round(u,10))
