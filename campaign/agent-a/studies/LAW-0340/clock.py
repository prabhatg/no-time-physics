"""LAW-0340. LAW-0339 host, compression and unaltered seven-gain analyzer below."""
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

from scipy.linalg import solve_triangular
def host(j):
    n=512
    def shell(s):
        k=n*(2*s-1)
        pool=np.random.default_rng([33642,j,s]).uniform(-s,s,(8*k,2))
        return pool[np.max(abs(pool),axis=1)>s-1][:k]
    U=np.vstack([shell(1),shell(2)])
    return U

def kernel(U,e,mu=1/16):
    # Sort by first null coordinate. k counts events strictly in this interval.
    idx=np.argsort(U[:,0])
    y=U[idx,1]
    n=len(y)
    D=np.eye(n)
    f=e/(.5+mu)*(1-e)**np.arange(n)*(1-2*np.arange(n)*e/(1-e)+np.arange(n)*(np.arange(n)-1)/2*(e/(1-e))**2)

    relation=np.tril((y[:,None]>y[None,:]).astype(float),k=-1)
    k=(relation@relation).astype(int)
    D-=relation*f[k]
    for i,j in zip(*np.tril_indices(12,-1)):
        assert k[i,j]==np.sum((y[i]>y[j+1:i])&(y[j+1:i]>y[j]))
    return idx,D

def compress(U,idx,m,mode):
    n=512
    ranks=U[:n].argsort(0).argsort(0)
    R=U[:n] if mode==0 else (2*ranks+1)/n-1
    V=np.column_stack([np.ones(n),*(leg.legvander(r,m)[:,1:] for r in R.T)])
    X=np.linalg.pinv(V)[1:]
    assert norm(X@V-np.eye(2*m+1)[1:])<1e-9
    return np.pad(X,((0,0),(0,len(U)-n)))[:,idx]

from scipy.linalg import svd,eigh_tridiagonal
from scipy.stats import t
from scipy.special import roots_legendre

def evaluate(C,M,m):
    C0,M0=reference(m)
    a=np.array(observe(C,M))
    b=np.array(observe(7*C,7*M))
    c=np.array(observe(C,-M))
    change=max(max(abs(a[5:12]-b[5:12])),max(abs(a[5:12]+c[5:12])))
    return [norm(C-C0)/norm(C0),norm(M-M0)/norm(M0),change,*a]

def continuum_cutoff(A,n,even):
    # Symmetric chirality includes the constant, antisymmetric excludes it.
    low=0 if even else 1
    l=np.arange(low,n+1)
    k=l[:-1]
    b=.25/np.sqrt((2*k+1)*(2*k+3))
    if even:b[0]*=np.sqrt(2)
    # Rephase iDelta by (-i)^l to obtain a real symmetric tridiagonal.
    d,V=eigh_tridiagonal(np.zeros(len(l)),b,lapack_driver='stevd')
    P=A[:,l]
    H=(P[:,:-1]*b)@P[:,1:].T
    # Real symmetric part from tridiagonal absolute value, by parity.
    F=P*np.where(l%4<2,1.,-1.)
    J=F@V
    B=(J*(abs(d)/2))@J.T
    indices=np.arange(len(B))
    B[(indices[:,None]-indices[None,:])%2!=0]=0
    return B,H-H.T

def continuum(L,nmax=2048):
    # Exact integration of polynomials up to nmax+32 before rounding.
    x,w=roots_legendre((nmax+34)//2)
    Ls=leg.legvander(x,32)[:,1:]
    A=(Ls.T*w)@leg.legvander(x/L,nmax)
    A*=np.sqrt(2*np.arange(nmax+1)+1)
    A*=(2*np.arange(1,33)+1)[:,None]/2
    i=np.arange(1,33)[:,None];k=np.arange(nmax+1)[None,:]
    A[(k<i)|((i-k)%2!=0)]=0.
    def mix(P,Q):return np.block([[P+Q,P-Q],[P-Q,P+Q]])/2
    for n in (256,512,1024,2048):
        P,M=continuum_cutoff(A,n,True)
        Q,N=continuum_cutoff(A,n,False)
        for m in (8,16,32):
            s=np.s_[:m,:m]
            C=mix(P[s],Q[s]);J=mix(M[s],N[s])
            try: vals=evaluate(C,J,m)
            except AssertionError:
                print("failed box rank or uncertainty",L,n,m,"condition %.9g"%np.linalg.cond(C),"min eig C %.9g"%np.linalg.eigvalsh(C)[0],flush=True)
                vals=[norm(C-reference(m)[0])/norm(reference(m)[0]),norm(J-reference(m)[1])/norm(reference(m)[1])]+[np.nan]*20
            yield [L,n,m,*vals]

def pair(j):
    U=host(j)
    epsilon=len(U)**(-.75)
    idx,D=kernel(U,epsilon,mu=0.)
    G=solve_triangular(D,np.eye(len(D)),lower=True,unit_diagonal=True)
    y=U[idx,1]
    R=np.tril((y[:,None]>y[None,:]).astype(float),k=-1)
    Delta=(G.T-G)/(2*epsilon);M=(R.T-R)/2
    def sym(J):
        left,s,_=svd(J,full_matrices=False,lapack_driver='gesdd')
        cov=(left*(s*.5))@left.T
        return cov
    C=sym(Delta);C0=sym(M)
    ratio=norm(Delta-M)/norm(M)
    rstate=np.hypot(norm(C-C0),.5*norm(Delta-M))/np.hypot(norm(C0),.5*norm(M))
    assert rstate<=np.sqrt(2)*ratio*(1+1.e-9)
    print('host',j,'epsilon %.8g relative Delta %.8g relative W %.8g absolute contraction %.8g'%(epsilon,ratio,rstate,rstate/(np.sqrt(2)*ratio)),flush=True)
    for mode in [0,1]:
        for m in [8,16,32]:
            X=compress(U,idx,m,mode)
            for k,(A,B) in enumerate(((C,Delta),(C0,M))):
                yield [j,mode,m,k,*evaluate(X@A@X.T,X@B@X.T,m)]

if __name__=='__main__':
    moments_check()
    b=np.array([x for L in [2,4,8,16] for x in continuum(L)])
    np.savetxt('clock_box.dat',b,fmt='%.12g')
    a=np.array([x for j in range(4) for x in pair(j)])
    np.savetxt('clock.dat',a,fmt='%.12g')
