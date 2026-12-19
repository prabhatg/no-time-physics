"""Representation-reduced open string. No magnetic indices or extra sector deletion."""
import numpy as np
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import scipy.sparse as sp
def log(*a):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in a))
def weight(r):
    p,q=r
    return F(p*p+q*q+p*q+3*p+3*q,4)
def dist(r,s):
    p=r[0]-s[0];q=r[1]-s[1]
    return max(abs(p),abs(q),abs(p+q))
def labels(cut):
    return [(p,i-p) for i in range(cut+1) for p in range(i+1)]
cases={'3':((1,0),(0,0),F(2)),'8':((1,1),(1,0),F(8,5)),'6':((2,0),(1,0),F(4,3))}
def leading(width,M=1):
    return np.prod([1/(2*M*x*(1-x)) for x in np.cumsum(width)[:-1]/sum(width)])
@lru_cache(None)
def setup(tag,cut,width):
    n=len(width);r,s,_=cases[tag];even=tag=='8'
    assert dist(r,s)==1
    L=labels(cut);m=len(L)
    A=np.array([[dist(i,j) for j in L] for i in L])
    W=np.array([float(weight(x)) for x in L])
    tr=np.array([(i-j)%3 for i,j in L])
    T=sp.csr_matrix((m**n,m**n))
    for i in range(n):
        T+=sp.kron(sp.eye(m**i),sp.kron(sp.csr_matrix(A==1,dtype=float),sp.eye(m**(n-i-1))),format='csr')
    words=np.array(list(product(range(m),repeat=n)))
    ends=np.full(len(words),L.index(r))
    pad=np.column_stack([ends,words,ends])
    mass=A[pad[:,1:],pad[:,:-1]].sum(1)
    el=W[words]@np.array(width)/sum(width)
    trial=tr[pad]
    assert np.all(np.diff(trial,axis=1).sum(axis=1)==0)
    charged=((mass>0)&(pad[:,1]!=ends)&(pad[:,-2]!=ends)).astype(float)
    src=np.all(words==L.index(r),axis=1).astype(float)
    dest=np.all(words==L.index(s),axis=1).astype(float)
    if even:
        dest+=np.all(words==L.index(s[::-1]),axis=1)
        conj=np.array([L.index(t[::-1]) for t in L])[words]@(m**np.arange(n-1,-1,-1))
        ii=np.arange(len(words));_,inv,sz=np.unique(np.minimum(ii,conj),return_inverse=True,return_counts=True)
        P=sp.csr_matrix((1/np.sqrt(sz[inv]),(ii,inv)))
        assert np.max(abs((P.T@P-sp.eye(P.shape[1])).data),initial=0)<1e-10
        assert np.max(abs((T@P-P@(P.T@T@P)).data),initial=0)<1e-10
        T=(P.T@T@P).tocsr()
        assert np.allclose(el,el[conj]) and np.all(mass==mass[conj])
        mass,el,charged,dest=[P.power(2).T@x for x in [mass,el,charged,dest]]
        src=P.T@src
    return T,mass,el,src,dest,charged
def system(tag,cut,width,k,R,M=1):
    T,m,e,u,v,c=setup(tag,cut,tuple(width))
    return sp.diags(m*M+e*R)-k*T,m*M,e*R,u,v,c
