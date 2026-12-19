"""LAW-0334 fixed spectral thresholds. Rank, flow and locality routines adapted
from LAW-0333 reader.py, order query from sample.py. Seeds in band-plan.md.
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

def coords(C):
    n=len(C)
    past=C.sum(0); future=C.sum(1)
    S=~(C|C.T|np.eye(n,dtype=bool))
    H=np.diag(S.sum(0))-S.astype(float)
    # Dense top eigenvector, no assumption of convergence in a nearly tied spectrum.
    w,V=eigh(H,subset_by_index=[n-1,n-1])
    perm=V[:,0].argsort().argsort()
    left=(S&(perm[:,None]>perm)).sum(1)
    right=S.sum(1)-left
    a,b=past+left,past+right
    fail=np.sum(((a[:,None]<a)&(b[:,None]<b))!=C)
    return (past-future)/n,(left-right)/n,fail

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

def scores(t,x,alg):
    P,G,M,f,meta=alg
    u=t+x;v=t-x
    X=np.c_[t,t*x,t*t+x*x,(u**3+v**3)/2]
    H=pi*np.c_[1-x*x-t*t,x*(1-x*x-3*t*t),2*t*(1-t*t-3*x*x),1.5*((1-u*u)*u*u+(1-v*v)*v*v)]
    Y=P@(G@(P.T@X))
    mid=abs(t)+abs(x)<.8
    t,x,Y,H=t[mid],x[mid],Y[mid],H[mid]
    one=np.ones(len(t))
    fit=lambda X,y:lstsq(X,y,rcond=None)[0]/pi
    co=[*fit(np.c_[one,x*x,t*t],Y[:,0]),*fit(np.c_[one,x,x**3,x*t*t],Y[:,1]),*fit(np.c_[one,t,t**3,t*x*x],Y[:,2]/2)]
    center=lambda a:a-a.mean(0)
    err=norm(center(Y-H),axis=0)/norm(center(H),axis=0)
    assert max(map(abs,local(t,x,H+[3.,-2.,1.,0.],H)))<1e-10
    assert local(t,x,H+np.outer(t*x,[1,0,0,0]),H)[0]>1e-4
    return [*meta,-co[1],-co[2],co[4],co[8],*err,*local(t,x,Y,H)]

class Query:
    # Private implementation of order matvec. No labels or spacings returned.
    def __init__(self,U):
        self.idx=[(a,a.argsort()) for a in U.argsort(0).T]
    def __call__(self,x):
        def f(a):return a.sum(axis=0)-2*a.cumsum(axis=0)+a
        return .25*sum(f(x[i])[j] for i,j in self.idx)

def pair(U):
    return (U[:,None,0]<U[:,0])&(U[:,None,1]<U[:,1])
def rms(d):return np.sqrt((d*d).mean())
def discrepancy(x,y):return min(rms(x-y),rms(x+y))

def host(D,N,n):
    # Threshold s/n >= L/(4π√256). L inferred from stratum counts.
    L=int(np.sqrt(N/n))
    assert N==L*L*n
    cut=n/(4*pi*16)
    op=LinearOperator((N,N),lambda v:-D(D(v)),dtype=float)
    for k in (72*L,88*L):
        l,V=eigsh(op,k=k,which='LA',tol=3e-13,v0=np.random.default_rng(31).normal(size=N))
        sig=np.sqrt(l.clip(0))
        if sig[0]<L*cut: break
    else: raise ArithmeticError('Insufficient modes')
    ok=sig>=L*cut
    V=V[:,ok]; s=sig[ok]
    assert len(s)%2==0
    assert np.max(abs(s[::2]-s[1::2]))<1e-7
    DV=D(V);J=V.T@DV
    assert norm(DV-V@J)<1e-7*norm(DV)
    return V[:n].copy(),s,J,L,cut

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

def stratum(j,s,n):
    N=n*(2*s-1)
    rng=np.random.default_rng([33412,j,s])
    p=rng.uniform(-s,s,(4*N,2))
    return p[np.max(abs(p),axis=1)>s-1][:N]

def study(n,j):
    U=stratum(j,1,n)[np.random.default_rng([33413,j,n]).permutation(n)]
    order=pair(U)
    t,x,fail=coords(order)
    t0=U.mean(1);x0=(U[:,0]-U[:,1])/2
    rows=[]
    for L in (2,3,4):
        U=np.vstack([U,stratum(j,L,n)])
        N=len(U)
        D=Query(U)
        v=np.zeros(N);v[:n]=np.arange(n)
        assert np.allclose(D(v)[:n],.5*(order.astype(float)-order.T)@v[:n])
        vals=host(D,N,n)
        for z in (1,1.4):
            alg=algebra(restrict(vals,z),1)
            for ref,(T,X) in enumerate(((t,x),(t0,x0))):
                rows.append([n,j,L,z,ref,fail,rms(t-t0),discrepancy(x,x0),*scores(T,X,alg)])
    return rows

if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as pool:
        rows=pool.starmap(study,[(n,j) for n in (256,512,1024) for j in range(6)],chunksize=1)
    np.savetxt(sys.stdout,np.vstack(rows),fmt='%.12g')
