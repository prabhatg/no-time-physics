"""Support, observable commutator smearings and Ward residuals. Independent of model.py."""
import json
from fractions import Fraction as F
from flint import nmod_mat
import numpy as np
from shared import get
from common import intervals
p=2000003
assert all(p%i for i in range(2,1416)) and 2*1024*p*p<2**53
def inv(A):
    n=len(A)
    if n==1:return -np.ones((1,1))
    h=n//2
    x,y=inv(A[:h,:h]),inv(A[h:,h:])
    U=np.zeros_like(A)
    U[:h,:h]=x
    U[h:,h:]=y
    U[:h,h:]=(-((x@A[:h,h:])%p)@y)%p
    return U
def port(W):
    # First 20 independent columns by dual triangular elimination.
    basis={}
    rows=[]
    for i,x in enumerate(W.T):
        y=x.copy()
        for j,u in basis.items():
            y=(y-y[j]*u)%p
        nz=np.flatnonzero(y)
        if len(nz):
            j=nz[0]
            basis[j]=y*pow(int(y[j]),-1,p)%p
            rows.append(i)
            if len(rows)==20:return rows
    assert False
def witness(d,n,label,w):
    X,R=get(d,n,0)
    z=np.rint(X*10**7).astype('int64')
    dt=z[:,0]-z[:,0,None]
    assert np.array_equal(R,(dt>0)&(dt*dt>sum((u-u[:,None])**2 for u in z.T[1:])))
    k=(1.*R@R).astype('int64')
    assert not np.any((k>0)&~R)
    E=R&(k==0)
    D=(1.*E@E)>=2
    end=D.any(0)
    start=D.any(1)
    routes=(end[:,None]&start&R).sum()
    contact=(end&start).sum()
    if n==128:
        i,j=(2,15) if d==2 else (1,19)
        assert not R[i,j] and not R[j,i]
    e=F(3,100)
    h=[e]+[0]*(len(w)-1)
    tab=[]
    for _ in range(int(k.max())+1):
        q=sum(a*b for a,b in zip(h,w))
        tab.append(q.numerator*pow(q.denominator,-1,p)%p)
        h=[(1-e)*h[0]]+[(1-e)*a+e*b for a,b in zip(h[1:],h)]
    B=(R*np.array(tab)[k]-np.eye(n))%p
    G=inv(B)
    assert not np.any((B@G-np.eye(n))%p)
    A=(G-G.T)%p
    W=(B+B.T)%p
    interior=np.flatnonzero(R.any(0)&R.any(1))
    v=interior[len(interior)//2]
    idx=port(A)
    P=A[:,idx]
    rank=lambda a:nmod_mat(a.astype(int).tolist(),p).rank()
    # J(vertex v) projection P^T [e_v e_v^T, B+B^T] P.
    Q=np.outer(P[v],(W[v]@P)%p)
    assert rank(P)==20 and rank((Q-Q.T)%p)==2
    T=(B.T@((B@P)%p))%p
    Z=(G.T@P)%p
    mat=lambda M:nmod_mat((M%p).astype(int).tolist(),p)
    h=(mat(P.T@P).inv()*mat(Z.T@Z)).charpoly()
    assert rank(np.hstack([P,T]))==40 and h.gcd(h.derivative()).degree()==0
    print("20-mode defect >=19 band, >=20 universal. indices",*idx)
    from leads import charge
    print(d,n,label,"vertex",v,"old rank 2, complete flux rank 20, deficit without rejects, repaired rank 0",*charge(R,k,w,B,G,P,p,v),flush=True)
if __name__=="__main__":
 for d,u,c,_ in json.load(open('witness.json')):
    for n in (128,256,512,1024):
        for label,w in zip(('BD','U','C'),([2,-4,2] if d==2 else [1,-9,16,-8],u,c)):
            witness(d,n,label,list(map(F,w)))
