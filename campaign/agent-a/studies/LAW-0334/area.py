"""Independent small-diamond 4D area test. See area-plan.md."""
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
from itertools import combinations
N=12288
rho=N/(2*np.pi/3)
norm=np.sqrt(rho/6)/(2*np.pi)
counts=np.array([16,28,48,N])
radii=(counts/N)**.25
assert radii[2]==.25

def draw(j):
    # Conditional on h, |x|/h has density 3r² and the time sign is unbiased.
    rng=np.random.default_rng(334710+j)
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
    for k in [96,160]:
        err=np.linalg.norm(W[:,:k]-V[:,:k]@J[:k,:k])/np.linalg.norm(W[:,:k])
        assert err<1e-7 and s[k-1]-s[k]>1e-9*s[0],(k,err)
    return V,s,(J-J.T)/2

def entropy(C,M,k):
    v,Q=eigh(1j*M)
    take=np.r_[0:k,len(v)-k:len(v)]
    assert v[-k]>v[-k-1]+1e-10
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
    for pairs in [48,80]:
        k=2*pairs
        for n,R in zip(counts[:3],radii[:3]):
            U=V[h<R,:k];assert len(U)==n
            C=(U*s[:k])@U.T/2
            M=U@J[:k,:k]@U.T;M=(M-M.T)/2
            A=4*np.pi*R*R*np.sqrt(rho)
            for z in [.4,.6]:
                rank=int(z*n**.75)
                S=entropy(C,M,rank)
                rows.append([j,D.nnz//2,pairs,z,n,R,A,rank,S])
    print('host',j,'links',D.nnz//2,flush=True)
    return rows

def stats(a):
    out=[]
    groups=[(48,.4),(48,.6),(80,.4),(80,.6)]
    ref=1/(48*np.pi)
    def ci(y):
        return y.mean(),student.ppf(.975,len(y)-1)*y.std(ddof=1)/np.sqrt(len(y))
    for P,z in groups:
        s=a[(a[:,2]==P)&(a[:,3]==z)].reshape(8,3,9)
        x=s[0,:,6]
        m=s[:,:,8]@(x-x.mean())/np.sum((x-x.mean())**2)
        out.append(m)
        print(P,z,'mean entropy',s[:,:,8].mean(0),'slope half95',*ci(m))
    for i,j in combinations(range(4),2):
        print('delta',j,'minus',i,*ci(out[j]-out[i]))
    print('reference',ref,'positive',all(m>e for m,e in map(ci,out)),
          'stable',all(abs(m)+e<=.05*out[0].mean() for m,e in [ci(out[j]-out[i]) for i,j in combinations(range(4),2)]),
          'within5',all(abs(m-ref)+e<=.05*ref for m,e in map(ci,out)))

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        path=tmp+'/lib.so'
        subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','area_links.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.links.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
        a=np.vstack([run(lib,j) for j in range(8)])
        np.savetxt('area.dat',a,fmt='%.12g')
        stats(np.loadtxt('area.dat'))
