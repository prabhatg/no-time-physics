"""LAW-0336 matched commutator. Order routines adapted from LAW-0335 uv.py.
"""
import os, sys
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[key]='1'
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.linalg import matmul_toeplitz

from numpy.linalg import norm,lstsq
pi=np.pi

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

def host(D,N,n):
    # Real block Krylov on D. A random block and two reorthogonalizations per step.
    # Validate retained subspace against D, not merely its squared compression.
    L=int(np.sqrt(N/n));assert n*L*L==N;cut=n/(4*pi*16)
    d=8;limit=208*L
    Q=np.empty((N,limit),order='F')
    B=np.random.default_rng(843).normal(size=(N,d))
    Q[:,:d]=np.linalg.qr(B,mode='reduced')[0]
    H=np.zeros((limit,limit))
    for m in range(d,limit+1,d):
        V=Q[:,:m]
        X=D(Q[:,m-d:m])
        for _ in range(2):
            h=V.T@X; X-=V@h; H[:m,m-d:m]+=h
        H[m-d:m,:m-d]=-H[:m-d,m-d:m].T
        if m in [q*L for q in (168,184,208)]:
            J=H[:m,:m]
            J=(J-J.T)/2
            w,U=eigh(-J@J,driver='evd')
            ok=w>=(L*cut)**2
            A=U[:,ok]
            if norm(X@A[-d:])<1.e-8:
                W=V@A;s=np.sqrt(w[ok]); R=A.T@J@A
                assert len(s)%2==0 and np.max(abs(s[::2]-s[1::2]))<1e-6
                assert norm(W.T@W-np.eye(len(s)))<1.e-9
                # Check action in blocks to avoid dense host matrices.
                err=0
                for i in range(0,len(s),d):
                    err+=norm(D(W[:,i:i+d])-W@R[:,i:i+d])**2
                assert np.sqrt(err)<2.e-7
                return W,s,R,L,cut
        if m<limit:Q[:,m:m+d]=np.linalg.qr(X,mode='reduced')[0]
    raise ArithmeticError('Block Krylov convergence')

def continuum(U,T,radius,check=False):
    # Box-averaged real covariance on zero-integral columns. The imaginary
    # part uses the exact order sign since bins are disjoint on each null axis.
    N=len(U)
    assert norm(T.sum(0))<1.e-8
    d=np.arange(N)
    r=np.arange(N+1,dtype=np.longdouble)
    v=r*r*np.log(np.maximum(1,r))
    a=np.array(np.log(2*radius/N)-1.5+(v[d+1]-2*v[d]+v[abs(d-1)])/2,float)
    C=np.zeros((T.shape[1],T.shape[1]))
    for ix in U.argsort(axis=0).T:
        X=T[ix]
        J=matmul_toeplitz((a,a),X,workers=1)
        if check:
            assert norm(J-a[abs(d[:,None]-d)]@X)<1e-9
        C-=X.T@J/(4*pi)
    return (C+C.T)/2

def experiment(j,z,vals,D,U,n):
    W,s,R,L,cut=vals
    k=(s>=z*L*cut).sum()
    assert k>0 and k%2==0
    W=W[:,-k:];s=s[-k:];R=R[-k:,-k:];V=W[:n]
    # Direct inner signed-pair cut and constant projection.
    Ds=V@R@V.T
    Ds=(Ds-Ds.T)/2
    w,Vp=eigh(-Ds@Ds,driver='evd')
    Vp=Vp[:,w>=(z*cut)**2]
    P=Vp@null_space(Vp.sum(0,keepdims=True))
    assert P.shape[1]%2==1 and norm(P.sum(0))<1e-8
    B=V.T@P
    Cs=B.T@(s[:,None]*B)/2
    Ms=B.T@R@B
    Cb=continuum(U[:n],P,1,check=(j==0))
    Mb=P.T@Query(U[:n])(P)
    # Minimal Euclidean correction in the host discarded subspace.
    lift=W@B
    b=np.ones(len(U))-W@W.sum(0)
    assert b.sum()>1.e-10 and abs(b@b-b.sum())<1e-8
    net=lift.sum(0,keepdims=True)
    T=lift-np.outer(b,net.ravel())/b.sum()
    assert norm(W.T@T-B)<1.e-8
    Ch=continuum(U,T,L)
    Mh=T.T@D(T)
    closure=norm(Mh-Ms)/norm(Ms)
    assert closure<1.e-8
    Q=null_space(net)
    assert norm((T-lift)@Q)<1.e-8
    meta=[n,j,z,k,P.shape[1],norm(T-lift)/norm(lift),norm(T[n:])/norm(T),closure]
    # Match labels, not the drive's global physical preparation.
    ranks=U[:n].argsort(0).argsort(0)
    u,v=(-1+2*(ranks+.5)/n).T
    t=(u+v)/2;x=(u-v)/2
    dt=np.sqrt(np.mean((t-U[:n].mean(1))**2))
    dx=np.sqrt(np.mean((x-(U[:n,0]-U[:n,1])/2)**2))
    h=(2/n)**2/12
    X=np.c_[t,t*x,t*t+x*x+h,(u**3+v**3+3*h*(u+v))/2]
    H=pi*np.c_[1-x*x-t*t,x*(1-x*x-3*t*t),2*t*(1-t*t-3*x*x),1.5*((1-u*u)*u*u+(1-v*v)*v*v)]
    Hbox=H+pi*np.c_[-h*np.ones(n),-3*h*x,-6*h*t,3*h-9*h*(u*u+v*v)-27*h*h/5]
    mid=abs(t)+abs(x)<.8
    def center(y):return y[mid]-y[mid].mean(0)
    goal=center(Hbox)
    assert local(t[mid],x[mid],Hbox[mid],H[mid])[2]<1e-3
    records=[]
    for floor in (1.e-10,1.e-13):
        for sm in [False,True]:
            basis=P@Q if sm else P
            f=lambda M:Q.T@M@Q if sm else M
            A=basis.T@X
            phase=A[:,0]@f(Ms)@A[:,2]
            assert abs(phase)>1.e-8
            combos=[(0,Cs,Ms),(1,Ch,Ms)] if sm else [(0,Cs,Ms),(1,Ch,Ms),(2,Cb,Mb),(3,Cb,Ms),(4,Cs,Mb)]
            for version,C,M in combos:
                C,M=f(C),f(M)
                C=(C+C.T)/2;M=(M-M.T)/2
                c,Lc=eigh(C,driver='evd')
                assert min(c)>0
                S=(Lc*np.sqrt(c))@Lc.T
                I=(Lc/np.sqrt(c))@Lc.T
                J=I@M@I
                d,Ae=eigh(.5j*(J-J.T),driver='evd')
                scale=max(abs(d))
                valid=scale<=2+1e-8
                # Post-score cross-check the actual two-point matrix and witness.
                two=C+.5j*M
                assert valid==(np.linalg.eigvalsh(two)[0]>=-1.e-10)
                if not valid:
                    witness=I@Ae[:,0]
                    assert abs(witness.conj()@two@witness-(1-scale/2))<1.e-9
                if version<3:assert valid
                deltaC=norm(C-f(Cs))/norm(f(Cs))
                deltaM=norm(M-f(Ms))/norm(f(Ms))
                raw=A[:,0]@M@A[:,2]/phase
                row=[*meta,dt,dx,floor,sm,version,deltaC,deltaM,raw,scale,valid]
                if not valid:
                    records.append([*row,*([-1]*10)])
                    continue
                ok=d>1.e-8
                bocc=(1/d[ok]-.5).clip(0)
                freq=np.log1p(1/bocc.clip(floor))
                Z=Ae[:,ok]
                G=S@(2*((Z*freq)@Z.T.conj()).imag)@I
                assert norm(G@C+C@G.T)<1.e-7*norm(C)
                assert norm(G@M+M@G.T)<1.e-7*norm(M)
                Y=basis@(G@A)
                g=(center(Y)*goal).sum(0)/(goal**2).sum(0)
                constraint,bias,cubic=local(t[mid],x[mid],Y[mid],H[mid])
                if version==0:base=Y;ref=cubic
                err=norm(center(Y-base)[:,3])/norm(goal[:,3])
                records.append([*row,len(d)-2*ok.sum(),sum(bocc<floor),constraint,cubic,*g,err,abs(cubic-ref)])
    return records

def run(j):
    n=512
    def shell(s):
        k=n*(2*s-1)
        pool=np.random.default_rng([33642,j,s]).uniform(-s,s,(8*k,2))
        return pool[np.max(abs(pool),axis=1)>s-1][:k]
    U=np.vstack([shell(i) for i in range(1,5)])
    D=Query(U)
    vals=host(D,len(U),n)
    return [row for z in [1,1.4] for row in experiment(j,z,vals,D,U,n)]

if __name__=='__main__':
    for j in range(6):
        np.savetxt(sys.stdout,np.array(run(j),dtype=float),fmt='%.12g')
        sys.stdout.flush()
