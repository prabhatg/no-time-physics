"""Two paired count-only rank hypotheses on 4D diamonds. See ar-plan.md."""
import os
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[name]='1'
from pathlib import Path
import ctypes as ct, subprocess,tempfile
import numpy as np
from scipy import sparse
from scipy.linalg import eigh, eigvalsh
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.special import xlogy
from scipy.stats import t as student
from math import isqrt

def cut(m,choice):
    m=int(m)
    if choice==0:return isqrt(m//2)
    t=int(np.ceil(m**.75/16))
    assert (16*(t-1))**4 < m**3 <= (16*t)**4
    return t
N=12288
rho=N/(2*np.pi/3)
norm=np.sqrt(rho/6)/(2*np.pi)
counts=np.array([16,28,48,80,128,224,N])
radii=(counts/N)**.25
assert radii[2]==.25

def draw(j):
    # Conditional on h, |x|/h has density 3r² and the time sign is unbiased.
    rng=np.random.default_rng(335710+j)
    h=np.concatenate([rng.uniform(a/N,b/N,b-a)**.25 for a,b in zip([0,*counts[:-1]],counts)])
    r=h*rng.random(N)**(1/3)
    t=(h-r)*rng.choice([-1,1],N)
    x=rng.normal(size=(N,3));x*= (r/np.linalg.norm(x,axis=1))[:,None]
    ix=t.argsort()
    return np.c_[t,x][ix],h[ix]

def kernel(lib,p):
    n=len(p);edges=np.empty((n*240,2),np.int32)
    m=lib.links(n,p.ctypes.data,edges.ctypes.data,len(edges))
    assert m>0
    L=sparse.csr_matrix((np.ones(m),edges[:m].T),shape=(n,n))
    return (L-L.T).tocsr()*norm

def host(D):
    A=LinearOperator(D.shape,matvec=lambda v:-(D@(D@v)),dtype=float)
    l,V=eigsh(A,k=168,ncv=238,which='LA',v0=np.random.default_rng(334).normal(size=N),tol=1e-11)
    s=np.sqrt(l[::-1]);V=np.ascontiguousarray(V[:,::-1])
    assert np.max(abs(s[0::2]-s[1::2]))<1e-7*s[0]
    assert np.max(abs(V.T@V-np.eye(len(s))))<1e-8
    # Direct action is checked by batches to avoid a wide sparse matmul.
    W=np.hstack([D@B for B in np.split(V,14,axis=1)])
    J=V.T@W
    for k in [2*cut(N,c) for c in (0,1)]:
        err=np.linalg.norm(W[:,:k]-V[:,:k]@J[:k,:k])/np.linalg.norm(W[:,:k])
        assert err<1e-7 and s[k-1]-s[k]>1e-9*s[0],(k,err)
    return V,s,(J-J.T)/2

def entropy(C,M,k):
    v,Q=eigh(1j*M)
    assert v[-k]>v[-k-1]+1e-10 and v[-k]>0
    # Real spans of retained vectors and their conjugates.
    P=np.sqrt(2)*np.column_stack([Q[:,-k:].real,Q[:,-k:].imag])
    assert np.linalg.norm(P.T@P-np.eye(2*k))<1e-7
    M=P.T@M@P; C=P.T@C@P
    c,U=eigh(C);assert c.min()>0
    I=(U/np.sqrt(c))@U.T
    d=eigvalsh(1j*(I@M@I))[k:]
    assert d.min()>1e-10 and d.max()<=2+1e-6
    # Generalized Hermitian eigensolve after changing the overall normalization.
    d2=eigvalsh(1j*M/norm,C/norm)[k:]
    assert np.allclose(d,d2,rtol=1e-8,atol=1e-10)
    b=(1/d-.5).clip(0)
    return (xlogy(1+b,1+b)-xlogy(b,b)).sum()

def run(lib,j):
    p,h=draw(j)
    if j==0:
        q=np.ascontiguousarray(p[::48])
        t=q[:,0];x=q[:,1:]
        C=np.tril(np.sum((x[:,None]-x)**2,2)<(t[:,None]-t)**2,-1).astype(float)
        L=C*((C@C)==0)
        assert np.allclose(kernel(lib,q).toarray(),norm*(L-L.T))
    D=kernel(lib,p)
    V,s,J=host(D)
    rows=[]
    for choice in (0,1):
        k=2*cut(N,choice)
        for n,R in zip(counts[:-1],radii[:-1]):
            U=V[h<R,:k];assert len(U)==n
            C=(U*s[:k])@U.T/2
            M=U@J[:k,:k]@U.T;M=(M-M.T)/2
            A=4*np.pi*np.sqrt(3*n/(2*np.pi))
            assert abs(A-4*np.pi*R*R*np.sqrt(rho))<1e-10
            rank=cut(n,choice)
            rows.append([j,D.nnz//2,choice,k//2,n,A,rank,entropy(C,M,rank)])
    print('host',j,'links',D.nnz//2,flush=True)
    return rows

def stats(a):
    def ci(y):
        return y.mean(),student.ppf(.975,len(y)-1)*y.std(ddof=1)/np.sqrt(len(y))
    def slope(y,x):
        assert np.ptp(x)>0
        return y@(x-x.mean())/np.sum((x-x.mean())**2)
    for first in [0,3]:
        print('primary' if first==0 else 'secondary')
        out=[]; G=[]; gates=[]
        for i in (0,1):
            s=a[a[:,2]==i].reshape(8,6,8)
            region=s[:,first:first+3,:]
            x=region[0,:,5]
            y=region[:,:,7]
            m=slope(y,x)
            out.append(m)
            b,h=ci(m)
            print(i,'ranks',region[0,:,6].astype(int),'S',y.mean(0))
            print(i,'slopes by host',m)
            print(i,'eta half95 %.9f %.9f'%(b,h))
            G.append(1/(4*b) if b>0 else np.nan)
            lo=1/(4*(b+h)) if b+h>0 else np.nan
            hi=1/(4*(b-h)) if b-h>0 else np.inf
            gates.append(lo<=1<=hi and (hi-lo)/2<.2)
            print(i,'G mean-inverse interval halfspan %.9f %.9f %.9f %.9f'%(G[-1],lo,hi,(hi-lo)/2))
            if not first:
                for c in (5,6,4):
                    X=region[0,:,c]
                    forecast=y.mean(1)+slope(y,X)*(s[0,3,c]-X.mean())
                    err=forecast-s[:,3,7]
                    print(i,'n80 '+{5:'area',6:'pairs',4:'volume'}[c]+' expected actual RMSE %.8f %.8f %.8f'%(forecast.mean(),s[:,3,7].mean(),np.sqrt((err**2).mean())))
        print('paired eta B-A half95 %.9f %.9f'%ci(out[1]-out[0]))
        ratio=max(G)/min(G) if np.isfinite(G).all() else np.inf
        print('G ratio %.8f common normalization passes'%ratio,all(gates) and ratio<1.20)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        path=tmp+'/lib.so'
        subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','ar_links.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.links.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
        a=np.vstack([run(lib,j) for j in range(8)])
        np.savetxt('ar.dat',a,fmt='%.12g')
        stats(np.loadtxt('ar.dat'))
