"""Rigorous Arb enclosure independent of model.py. No numerical eigenvectors trusted."""
import json,math,sys
from fractions import Fraction as F
import numpy as np
from flint import arb,arb_mat,ctx,acb_mat,acb
from shared import get
from common import intervals

ctx.prec=112
def check(d,n,label,w):
    _,R=get(d,n,0)
    k=intervals(R)
    e=F(3,100)
    def weight(j):
        x=e*sum(F(a)*math.comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(w) if i<=j)
        return arb(x.numerator)/x.denominator
    t=[weight(j) for j in range(k.max()+1)]
    inds=range(n)
    def make(f):
        return arb_mat([[f(i,j) for j in inds] for i in inds])
    B=make(lambda i,j:t[k[i,j]] if R[i,j] else -int(i==j))
    G=B.inv()
    A=(G-G.transpose())/2
    # S=sqrt(-A²). Propose any dyadic Q. Only the enclosed residual is trusted.
    a=np.array(A.tolist(),float)
    l,u=np.linalg.eigh(1j*a)
    q=((u*np.sqrt(abs(l)))@u.conj().T).real
    Q=arb_mat(q.tolist())
    P=Q*Q.transpose()
    err=P*P+A*A
    delta=sum(x*x for x in err.entries()).sqrt().sqrt().upper()
    assert 0<delta<arb('1e-6')
    S=make(lambda i,j:P[i,j]+arb(0,delta))
    T=make(lambda i,j:4*S[i,j]*A[i,j] if R[i,j] else 0)
    U=make(lambda i,j:G[i,j] if R[i,j] else 0)
    _,rep=np.unique(R.astype(int)-R.T,axis=0,return_index=True)
    reps=[int(i) for i in rep if R[i].any() or R[:,i].any()]
    def element(i,j):
        return acb(S[i,j],A[i,j])**2
    D=acb_mat([[element(i,j)+acb(1)/1000 for j in reps] for i in reps])
    assert all(x.is_finite() for x in D.inv().entries())
    v=arb_mat([[1 for i in inds]])*T
    assert (v*S*v.transpose())[0,0]>arb('1e-10')
    H=(make(lambda i,j:int(i==j))-T*U).inv()
    J=H*T
    assert max(abs(x).lower() for x in (J-T).entries())>arb('1e-12')
    if n==128:
        i,j=(2,15) if d==2 else (1,19)
        assert not R[i,j] and not R[j,i] and J[i,j].contains(0) and J[j,i].contains(0)
    L=R&(k==0)
    diamond=(L.astype(int)@L)>=2
    routes=diamond.any(0)[:,None]&diamond.any(1)&R
    if routes.any():
        assert max(abs(J[int(i),int(j)]).lower() for i,j in zip(*np.where(routes)))>arb('1e-6')
    print(d,n,label,'active classes',len(reps),'dressed positive, bare obstruction, route',int(routes.any()),flush=True)
for d,u,c,_ in json.load(open('witness.json')):
    for n in map(int,sys.argv[1:]):
        for label,w in zip(('BD','U','C'),([2,-4,2] if d==2 else [1,-9,16,-8],u,c)):
            check(d,n,label,w)
