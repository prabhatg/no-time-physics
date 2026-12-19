"""Parent Hamiltonians, exact dyadic coefficients before singlet reduction."""
import numpy as np
from chains import setup,abelian
from functools import lru_cache
from scipy.linalg import eigh
models={'U4':[(0,4)],'U6':[(0,6)],'S4':[(1,4)],'joint':[(0,4),(1,2)]}
def raw(color,n):
    T,V,C,N=(setup if color else abelian)(n,np.ones(n-1),unit=True)
    # step .5 -> step sqrt(2)/n, all matrices below are integral
    A=T.toarray()
    W=64*V.toarray()
    M=np.diag(N@((-1.)**np.arange(n)))
    O=np.diag(2*N[:,0]-1-color)
    c=C.toarray() if color else np.zeros_like(A)
    out=[]
    for x in (A,W,M,O,c):
        y=x.astype('int64')
        assert np.array_equal(y,x) and np.array_equal(y,y.T)
        out.append(y)
    for x in out[:-1]:assert not (x@out[-1]-out[-1]@x).any()
    return out
def sides(A):
    I=np.eye(len(A))
    return np.kron(A,I),np.kron(I,A)
def join(parts):
    result=parts[0]
    for p in parts[1:]:
        result=[np.kron(X,np.eye(len(Y)))+np.kron(np.eye(len(X)),Y) for X,Y in zip(result,p)]
    return result
@lru_cache(None)
def cell(key):
    pieces=[]
    for s,n in models[key]:
        A,W,M,O,C=raw(s,n)
        c,Q=eigh(C)
        P=Q[:,abs(c)<1e-9]
        pieces.append([P.T@X@P for X in (A*n/(2*np.sqrt(2)),W*np.sqrt(2)/(32*n),M*(.75 if s else 1.),O/2)])
    return join(pieces)
def parity(d,sign):
    idx=np.triu_indices(d,k=0 if sign==1 else 1)
    P=np.eye(d*d).reshape(d,d,d*d)
    Q=P[idx]+sign*P[idx[::-1]]
    return (Q/np.linalg.norm(Q,axis=1)[:,None]).T
def pair(key,g,mode='link'):
    T,V,M,O=cell(key)
    H=T+V+M
    L,R=sides(H)
    Y,Z=sides(V-T)
    U,W=sides(2*T)
    link=np.kron(O,O)
    if mode=='commute':link=np.kron(H,H)
    return L+R+g*link,Y-Z,U+W,L-R,Y+Z,link
def gibbs(E,b=.25):
    a=np.exp(-b*E)
    return a/a.sum()
def support(key,b=.25):
    T,V,M,O=cell(key)
    E,Q=eigh(T+V+M)
    p=gibbs(E,b)
    return (p@np.diag(Q.T@(V-T)@Q)-p@E)/2
def diag(H,d):
    E=[];Q=[];P=[]
    for j in (1,-1):
        R=parity(d,j)
        a,u=eigh(R.T@H@R)
        E.extend(a);Q.append(R@u);P.extend([j]*len(a))
    Q=np.hstack(Q)
    E=np.array(E)
    assert np.linalg.norm(H@Q-Q*E)<1e-9
    return E,Q,np.array(P)
