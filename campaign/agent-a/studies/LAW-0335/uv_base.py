"""LAW-0335 fixed-exterior control. Helpers adapted from LAW-0334 band.py.
"""
import os, sys
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[key]='1'
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.special import xlogy
from numpy.linalg import norm,lstsq
pi=np.pi

def algebra(block,shift):
    P,M,C,k=block
    if shift:
        T=null_space(P.sum(0,keepdims=True))
        P,M,C=P@T,T.T@M@T,T.T@C@T
        assert norm(P.sum(0))<1e-9
    c,L=eigh(C);assert c.min()>0
    S=(L*np.sqrt(c))@L.T
    I=(L/np.sqrt(c))@L.T
    Y=I@M@I
    d,A=eigh(1j*(Y-Y.T)/2)
    assert max(abs(d))<2+1e-7 and sum(abs(d)<1e-8)==shift
    ok=d>1e-8
    b=(1/d[ok]-.5).clip(0)
    ent=(xlogy(1+b,1+b)-xlogy(b,b)).sum()
    f=np.log1p(1/b.clip(1.e-10))
    U=A[:,ok]
    G=S@(2*((U*f)@U.T.conj()).imag)@I
    assert norm(G@C+C@G.T)<1e-7*norm(C)
    assert norm(G@M+M@G.T)<1e-7*norm(M)
    return P,G,M,f,[k,len(d)+shift,len(b),sum(b<1e-10),ent]

def local(t,x,Y,H):
    tr=np.arange(len(t))%2==0
    B=np.c_[-2*(t*t-x*x),-2*x,t]
    residual=(B*Y[:,:3]).sum(1)
    g=lstsq(B[tr],-residual[tr],rcond=None)[0]
    a,b=(Y[:,:2]+g[:2]).T
    projected=3*(t*t-x*x)*a+6*x*b
    center=lambda a:a[~tr]-a[~tr].mean()
    cubic=norm(center(projected-Y[:,3]))/norm(center(H[:,3]))
    return norm((residual+B@g)[~tr])/norm((B*H[:,:3])[~tr]),(Y[:,0]+g[0]-H[:,0]).mean()/pi,cubic

class Query:
    # Private implementation of order matvec. No labels or spacings returned.
    def __init__(self,U):
        self.idx=[(a,a.argsort()) for a in U.argsort(0).T]
    def __call__(self,x):
        def f(a):return a.sum(axis=0)-2*a.cumsum(axis=0)+a
        return .25*sum(f(x[i])[j] for i,j in self.idx)

def restrict(vals,z):
    V,s,J,L,cut=vals
    k=(s>=z*L*cut).sum()
    assert k>0 and k%2==0
    B,R=np.linalg.qr(V[:,-k:],mode='reduced')
    M=R@J[-k:,-k:]@R.T
    M=(M-M.T)/2
    l,U=eigh(-M@M,driver='evd')
    P=U[:,l>=(z*cut)**2]
    assert P.shape[1]%2==0
    return B@P,P.T@M@P,P.T@((R*s[-k:])@R.T/2)@P,k
