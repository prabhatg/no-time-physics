"""Independent Gaussian patch audit. Fixed-count draws and complete patch observations."""
import os
for env in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[env]='1'
import numpy as np
import scipy.linalg as la
from scipy.stats import t

def kernel(pts,eps):
    n=len(pts)
    v=pts[:,1]
    A=np.zeros((n,n))
    for i in range(1,n):
        # pts sorted first by u then v, ties have probability zero
        j=np.flatnonzero(v[:i]<v[i])
        # Interior events have j<u<i and v[j]<v<v[i]. Use prefix count table.
        A[i,j]=1.
    # vectorized active count query, interior = strict predecessor relation squared
    # Total rank count along [0,u) and [0,v).
    rank=v.argsort().argsort()
    T=np.zeros((n+1,n+1),dtype=np.int32)
    T[np.arange(n)+1,rank+1]=1
    T.cumsum(axis=0,out=T);T.cumsum(axis=1,out=T)
    i,j=np.nonzero(A)
    k=T[i,rank[i]]-T[j+1,rank[i]]-T[i,rank[j]+1]+T[j+1,rank[j]+1]
    assert np.min(k)>=0
    if n<=128:assert np.array_equal((A@A)[i,j],k)
    q=eps/(1-eps)
    A[i,j]=eps*(1-eps)**k*(1-2*k*q+k*(k-1)*q*q/2)
    return A

def gauss(A,B,extra=0.):
    ls=la.eigvalsh(B,A)
    ld=2*np.log(la.cholesky(A).diagonal()).sum()
    return np.exp(-.5*(extra+ld+np.log(1+1j*ls).sum()))

def direct(C,I):
    Q=np.eye(len(C))-C
    P=Q.copy()
    P[np.ix_(I,I)]=np.eye(len(I))
    return gauss((P.T@P+Q.T@Q)/2,(P+P.T-Q-Q.T)/4)

def embedded(C,I,E):
    a=C[np.ix_(I,I)]
    b=C[np.ix_(I,E)]
    u=np.eye(len(I))
    d=u-a
    f=np.eye(len(E))-C[np.ix_(E,E)]
    h=la.solve_triangular(f.T,b.T).T
    G=la.solve_triangular(d,u,lower=True)
    x=G@h
    R=u+h@h.T
    W=u-a/2
    V=W.T@la.solve(R,W,assume_a='pos')+a.T@a/4
    phase=(a+a.T)/4
    z=gauss(V,phase,2*np.log(la.cholesky(R).diagonal()).sum())
    fz=gauss((u+d.T@d)/2,phase)
    L=x-h
    assert np.max(abs(a@x-L))<1e-10
    # Conditional affinity reduction from the difference in exterior-driven means.
    M=u+G@G.T
    sh=(np.prod(1+la.eigvalsh(L@L.T,M)/2))**(-.5)
    bound=sh*abs(fz)
    assert abs(z)<=bound+1e-10
    return z,fz,bound,np.sum(x*x)/4,np.sum(h*h)/4

rng=np.random.default_rng(340315)
with open('patch.dat','w') as f:
    for n in (64,128,256,512,1024,2048):
        A={0:[],1:[]}
        r=n**.25
        a=.5-.5/np.sqrt(r)
        b=1-a
        for j in range(12):
            pts=rng.random((n,2));pts=pts[pts[:,0].argsort()]
            ins=np.all((pts>=a)&(pts<=b),axis=1)
            ext=np.all(pts<=b,axis=1)&~ins
            I,E=np.flatnonzero(ins),np.flatnonzero(ext)
            K=kernel(pts,n**(-.75))
            for mass2 in A:
                C=K/(.5+mass2/(2*r))
                z,fz,bound,w,h=embedded(C,I,E)
                if n<=128:
                    assert abs(direct(C,I)-z)<1e-9
                    assert abs(direct(C[np.ix_(I,I)],np.arange(len(I)))-fz)<1e-9
                row=[z.real,z.imag,fz.real,fz.imag,abs(z),abs(fz),abs(fz)-abs(z),bound,w,h]
                A[mass2].append(row)
                print(n,j,mass2,len(I),len(E),*['%.11g'%v for v in row],file=f)
        for mass2,X in A.items():
            data=np.array(X)
            print('n m2',n,mass2,'zRe zIm freshRe freshIm vis freshVis gap bound fullEnergy offEnergy')
            print('means',' '.join('%.7g'%x for x in data.mean(axis=0)))
            hw=t.ppf(.975,11)*data.std(axis=0,ddof=1)/np.sqrt(12)
            print('halfwidth',' '.join('%.7g'%x for x in hw))
            if n==2048:print('mean gap > .02',bool(data[:,6].mean()>.02),'lower > .02',bool(data[:,6].mean()-hw[6]>.02))
print('full determinant and fresh comparisons passed at n=64,128')
