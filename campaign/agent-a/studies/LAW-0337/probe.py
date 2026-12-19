"""Compact detector windows. One full order solve per sample, no spectral rank choice."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.linalg import eigh,eigvalsh
from scipy.optimize import brentq
from scipy.special import xlogy
import sys
width=.36
dist=np.array([.56,1.44])
def f(t):return xlogy(t*t,abs(t))
def box(r):return (f(r+1)+f(r-1)-2*f(r))/(2*np.pi)
def invert(q):
    if q<box(1):return -1
    return width*brentq(lambda r:box(r)-q,1,1024)
def get(j,n):
    U=np.random.default_rng([33752,j]).uniform(-1,1,(n,2))
    # Each temporal pair and spatial pair are opposite corners of a null square.
    cols=[]
    for axis in ([1,1],[1,-1]):
        for d in dist:
            for sign in (-1,1):
                center=sign*d*np.array(axis)/2
                cols.append((np.abs(U-center)<width/2).all(1))
    F=np.stack(cols,axis=1).astype(float)
    sizes=F.sum(0)
    if min(sizes)==0: return [j,n,0,*sizes]
    F/=sizes
    G=F[:,1::2]-F[:,::2]
    assert np.max(abs(G.sum(0)))<1e-13
    C=(U[:,None,0]<U[:,0])&(U[:,None,1]<U[:,1])
    D=.5*(C.astype(float)-C.T)
    k=(F.T@D@F)[::2,1::2].diagonal()
    np.testing.assert_allclose(k,[.5,.5,0,0],atol=1e-12)
    # S = G^T |iD| G / 2. Resolve the full host, including every non-null direction.
    l,V=eigh(-D@D,driver='evd')
    assert l[0]>-1e-8
    Y=V.T@G
    S=Y.T@(np.sqrt(l.clip(0))[:,None]*Y)/2
    if j==0:
        p,Z=eigh(1j*D,driver='evd')
        R=Z.conj().T@G
        T=R.conj().T@(p.clip(0)[:,None]*R)
        np.testing.assert_allclose(S+.5j*(G.T@D@G),T,atol=2e-7)
    # Exact continuum vacuum on disjoint null bins, with the same order commutator.
    ranks=U.argsort(0).argsort(0)
    a=np.arange(n+1,dtype=np.longdouble);h=a*a*np.log(np.maximum(1,a))
    t=np.arange(n)
    table=np.array(np.log(2/n)-1.5+(h[t+1]-2*h[t]+h[abs(t-1)])/2,float)
    B=sum(G.T@(-table[abs(r[:,None]-r)]/(4*np.pi))@G for r in ranks.T)
    for A in (S,B):
        assert min(eigvalsh(A+.5j*(G.T@D@G)))>-1e-9
    s,b=[A.diagonal() for A in (S,B)]
    assert (s>0).all() and (b>0).all()
    scale=s[0]/b[0]
    pred=scale*b
    err=abs(pred-s)/s
    p=lambda x:(1+np.exp(-x/2))/2
    slope=(s[1]-s[0])/(b[1]-b[0]); noise=s[0]-slope*b[0]
    two=noise+slope*b
    delta=np.array([-1,1,1,-1])
    assert abs(delta@(two-slope*b))<1.e-10
    # Common calibration scale from Tn and the exact box benchmark.
    flat=box(dist/width)
    implied=[invert(v*flat[0]/s[0]) for v in (s[1],s[3],b[1]*scale,b[3]*scale)]
    cover=2*np.sqrt((np.max(abs(U),axis=1)<dist[1]/2).mean())
    # Noise benchmark: two alternative Gaussian preparations indistinguishable on
    # the full span of four signed fields after adding independent phase noise.
    gap=(S-B+S.T-B.T)/2
    threshold=max(0,-min(eigvalsh(gap)))
    N=threshold*np.eye(4)
    assert min(eigvalsh(gap+N))>=-1.e-10
    np.testing.assert_allclose(B+gap+N,S+N,atol=1e-10)
    return [j,n,1,*sizes,*k,*s,*b,scale,*err[1:],*p(s),*(p(pred)-p(s))[1:],
            slope,noise,*((two-s)/s)[2:],delta@s,delta@b,delta@(s-scale*b),delta@(s-two),
            cover,*implied,threshold,max(eigvalsh(gap)),min(eigvalsh(gap)),*np.abs(p(s)-p(b))]
if __name__=='__main__':
    for j in range(8):
        for n in [512,1024]:
            row=get(j,n)
            print(' '.join('%.13g'%x for x in row),flush=True)
