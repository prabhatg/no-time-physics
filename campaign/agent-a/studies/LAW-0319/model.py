from functools import lru_cache
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from staggered import graph
@lru_cache(None)
def ops(n,q,cut):
    T,L,M=graph(n,q,cut)
    D=L-.25*(-1.)**np.arange(n)+q
    i,j=T.nonzero()
    e=np.argmax(abs(L[i]-L[j]),axis=1)
    return T,L,M,D,i,j,e
def coeff(a,rate=1,mode='dual'):
    v=(a+np.roll(a,1))/2;u=np.roll(v,-1)
    return rate*((v+u)/2 if mode=='smooth' else a),rate*(1/a if mode=='edge' else 1/np.sqrt(v*u))
def matrix(A,B,q,m=0,cut=3):
    T,L,M,D,i,j,e=ops(len(A),q,cut)
    h=T.copy();h.data=-B[e]*.5
    return h+diags(m*M+.5*(D*D@A))
def ground(H,k=1):
    v=np.ones(H.shape[0])/np.sqrt(H.shape[0]);v[H.diagonal().argmin()]+=1
    z,Q=eigsh(H,k=k,v0=v,which='SA',tol=1e-11)
    assert np.linalg.norm(H@Q-Q*z)<1e-7
    return z,Q
def light(a,mode,cut=3):
    A,B=coeff(a,mode=mode);V=sum(a)
    base=ground(matrix(A,B,0,0,cut))
    mass=ops(len(A),0,cut)[2]
    sigma=(len(A)/2-base[1][:,0]**2@mass)/V
    s=ground(matrix(A,B,0,.02,cut))[0][0]
    e=lambda q,m:ground(matrix(A,B,q,m,cut))[0][0]
    return np.array([sigma,(e(.25,0)-base[0][0])/V,(e(.25,.02)-s)/V,(e(.5,.02)-s)/V,np.log(B)@((-1.)**np.arange(len(B)))])
