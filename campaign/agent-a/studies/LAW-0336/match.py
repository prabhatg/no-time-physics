"""Finite current moments of the Minkowski vacuum. Run with one BLAS thread."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.linalg import block_diag
from numpy.polynomial import legendre as leg
from numpy.linalg import norm,lstsq
from scipy.linalg import eigh
pi=np.pi

def covariance(i,j):
    # First entry is pi times symmetric covariance, second is real commutator.
    c=Q(-2,((i-j)**2-1)*((i+j+1)**2-1)) if (i-j)%2==0 else Q(0)
    d=Q(j-i,(2*i+1)*(2*j+1)) if abs(i-j)==1 else Q(0)
    return c,d

def moments_check(m=12):
    # Independent rational integration on the two ordered triangles.
    def monomial(a,b):
        v=Q(1,(b+1)*(a+b+2))
        return -v*(Q(1,a+b+2)+sum(Q(1,k) for k in range(1,b+2))),v
    L=np.empty((m+1,m+1),dtype=object)
    S=L.copy()
    P=np.zeros_like(L)
    for i,j in np.ndindex(L.shape):
        L[i,j],S[i,j]=monomial(i,j)
        if j<=i:P[i,j]=(-1)**(i-j)*comb(i,j)*comb(i+j,j)
    L=P@L@P.T;S=P@S@P.T
    for i in range(1,m+1):
        for j in range(1,m+1):
            assert covariance(i,j)==(-L[i,j]-L[j,i],S[j,i]-S[i,j])

def coeff(q,m):
    v=leg.poly2leg(q)
    return np.pad(v,(0,max(m+1-len(v),0)))[:m+1]

def local(t,x,Y,H):
    tr=np.arange(len(t))%2==0
    B=np.c_[-2*(t*t-x*x),-2*x,t]
    r=(B*Y[:,:3]).sum(1)
    g=lstsq(B[tr],-r[tr],rcond=None)[0]
    a,b=(Y[:,:2]+g[:2]).T
    E=3*(t*t-x*x)*a+6*x*b
    h=lambda a:a[~tr]-a[~tr].mean()
    return norm((r+B@g)[~tr])/norm((B*H[:,:3])[~tr]),norm(h(E-Y[:,3]))/norm(h(H[:,3]))

def scores(G):
    m=len(G)//2
    a=((np.arange(64)+.5)/32-1)*.8
    u,v=np.meshgrid(a,a,indexing='ij')
    u=u.ravel();v=v.ravel(); t=(u+v)/2;x=(u-v)/2
    poly=([0,1],[0,0,1],[0,0,0,1],[1,0,-3,0,3,0,-1])
    X=np.stack([coeff(p,m)[1:] for p in poly],axis=1)
    p,q=np.split(block_diag(X,X),2,axis=1)
    A=np.c_[(p[:,0]+q[:,0])/2,(p[:,1]-q[:,1])/4,(p[:,1]+q[:,1])/2,
            (p[:,2]+q[:,2])/2,(p[:,2]-q[:,2])/2,p[:,3],q[:,3]]
    R=leg.legvander(a,m)[:,1:]
    Y=np.repeat(R@(G@A)[:m],64,axis=0)+np.tile(R@(G@A)[m:],(64,1))
    M=1-u*u;N=1-v*v
    H=pi*np.c_[(M+N)/2,(M*u-N*v)/2,M*u+N*v,
          1.5*(M*u*u+N*v*v),1.5*(M*u*u-N*v*v),-6*u*M**3,-6*v*N**3]
    assert max(local(t,x,H,H))<1e-12
    K=H.copy();K[:,3]*=1.5
    assert abs(local(t,x,K,H)[1]-.5)<1e-12
    centered=lambda w:w-w.mean(0)
    g=(centered(Y)*centered(H)).sum(0)/(centered(H)**2).sum(0)
    err=norm(centered(Y-H),axis=0)/norm(centered(H),axis=0)
    return np.array([*local(t,x,Y,H),*g,*err])

def reference(m):
    C=np.zeros((m,m));M=C.copy()
    for i,j in np.ndindex(C.shape):
        C[i,j],M[i,j]=covariance(i+1,j+1)
    k=2/(2*np.arange(1,m+1)+1); f=np.outer(k,k)
    return (block_diag(C/f,C/f)/pi,block_diag(M/f,M/f))

def observe(C,M):
    M=(M-M.T)/2;C=(C+C.T)/2
    v,U=eigh(C,driver='evd');assert v[0]>0
    L=(U*np.sqrt(v))@U.T;I=(U/np.sqrt(v))@U.T
    H=I@M@I
    d,A=eigh(.5j*(H-H.T),driver='evd')
    assert min(abs(d))>1e-10 and max(abs(d))<2+1e-8
    occ=1/abs(d)-.5
    f=np.sign(d)*np.log1p(1/occ.clip(1.e-10))
    G=L@((-1j*A*f)@A.conj().T).real@I
    assert norm(G@C+C@G.T)<1.e-7*norm(C)
    assert norm(G@M+M@G.T)<1.e-7*norm(M)
    return [min(abs(d)),max(abs(d)),sum((d>0)&(occ<1e-10)),*scores(G)]

def case(j):
    n=512
    def shell(s):
        k=n*(2*s-1)
        pool=np.random.default_rng([33642,j,s]).uniform(-s,s,(8*k,2))
        return pool[np.max(abs(pool),axis=1)>s-1][:k]
    U=np.vstack([shell(1),shell(2)])
    order=(U[:,None,0]<U[:,0])&(U[:,None,1]<U[:,1])
    D=.5*(order.astype(float)-order.T)
    # Direct complex diagonalization of the whole host without a band cut.
    d,Z=eigh(1j*D,driver='evd')
    ok=d>0
    W=(Z[:n,ok]*d[ok])@Z[:n,ok].conj().T
    M=D[:n,:n]
    assert norm(2*W.imag-M)<1e-10*norm(M)
    ranks=U[:n].argsort(0).argsort(0)
    a=np.arange(n+1,dtype=np.longdouble);h=a*a*np.log(np.maximum(1,a))
    p=np.arange(n)
    log=np.array(np.log(2/n)-1.5+(h[p+1]+h[abs(p-1)]-2*h[p])/2,float)
    Cbin=-sum(log[abs(r[:,None]-r)] for r in ranks.T)/(4*pi)
    for m in [8,16,32]:
        C0,M0=reference(m)
        for mode,R in enumerate([U[:n],(2*ranks+1)/n-1]):
            V=np.column_stack([np.ones(n),*(leg.legvander(r,m)[:,1:] for r in R.T)])
            X=np.linalg.pinv(V)[1:]
            assert norm(X@V-np.eye(2*m+1)[1:])<1e-9
            Mx=X@M@X.T
            for ver,C,J in [(0,C0,M0),(1,X@W.real@X.T,Mx),(2,X@Cbin@X.T,Mx)]:
                yield [j,m,mode,ver,np.linalg.cond(V),norm(J-M0)/norm(M0),norm(C-C0)/norm(C0),*observe(C,J)]
if __name__=='__main__':
    import sys
    moments_check()
    for j in range(4):
        np.savetxt(sys.stdout,list(case(j)),fmt='%.12g')
        sys.stdout.flush()
