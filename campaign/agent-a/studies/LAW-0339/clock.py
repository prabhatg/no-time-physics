"""LAW-0339 Gaussian-field clocks. Analysis and reference adapted from LAW-0336/match.py."""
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

def reduced(Y,X,method,orientation=1,q=.5):
    # C = right @ right.T. Whiten first without forming a possibly ill-conditioned C.
    from scipy.linalg import qr,svd
    A=np.hstack([np.sqrt(q)*Y,.5/np.sqrt(q)*X])
    if method==0:
        Q,R=qr(A.T,mode="economic")
        right=R.T
        F=Q.T
    else:
        U,s,F=svd(A,full_matrices=False,lapack_driver='gesvd')
        right=U*s
    Y0,X0=np.hsplit(F,2)
    H=2*orientation*(Y0@X0.T-X0@Y0.T)
    d,W=eigh(.5j*(H-H.T),driver="evd")
    assert max(abs(d))<2+1.e-10
    occ=1/abs(d)-.5
    f=np.sign(d)*np.log1p(1/occ.clip(1.e-10))
    B=((-1j*W*f)@W.conj().T).real
    G=right@B@np.linalg.inv(right)
    # Check that covariance and commutator remain fixed in whitened units.
    assert norm(B+B.T)<1.e-9 and norm(B@H+H@B.T)<1.e-9
    return np.array([min(abs(d)),max(abs(d)),sum((d>0)&(occ<1e-10)),*scores(G)])

def moments_host(j,epsilon):
    U=host(j)
    idx,D=kernel(U,epsilon)
    # Repeat with the other null rank used as the topological extension.
    idx2,E=kernel(U[:,::-1],epsilon)
    permutation=idx2.argsort()[idx]
    assert np.array_equal(E[permutation][:,permutation],D)
    for mode in (0,1):
        for m in (8,16,32):
            X=compress(U,idx,m,mode)
            Y=solve_triangular(D.T,X.T,lower=False,unit_diagonal=True).T
            U2=solve_triangular(E.T,X[:,permutation.argsort()].T,lower=False,unit_diagonal=True).T[:,permutation]
            residual=norm(Y@D-X)/norm(X)
            C0,M0=reference(m)
            for variant,sign,q in [(0,1,.5),(1,-1,.5),(2,1,.125)]:
                a=reduced(Y,X,0,sign,q)
                b=reduced(U2,X,1,sign,q)
                err=max(abs(a-b));cond=np.linalg.cond(np.hstack([np.sqrt(q)*Y,.5/np.sqrt(q)*X]))
                C=q*Y@Y.T+.25/q*X@X.T
                M=sign*(Y@X.T-X@Y.T)
                yield [j,epsilon,mode,m,variant,residual,cond,err,norm(C-C0)/norm(C0),norm(M-M0)/norm(M0),*a]

def summary(A):
    from scipy.stats import t
    def half(x):return t.ppf(.975,3)*x.std(0,ddof=1)/2
    for m in (8,16,32):
        C,M=reference(m)
        baseline=np.asarray(observe(C,M))
        assert max(abs(baseline[5:12]))>0
        print('m',m,'analytic consistency cubic gains',*np.round(baseline[3:12],6))
        for e in (.5,1/64):
            for mode in [0,1]:
                for variant in [0,1,2]:
                    r=A[(A[:,3]==m)&(A[:,2]==mode)&(A[:,1]==e)&(A[:,4]==variant)]
                    assert len(r)==4 and np.array_equal(r[:,0],np.arange(4))
                    means=r[:,13:22].mean(0)
                    dr=means[2:]-baseline[5:12]
                    ae=max(abs(dr)); re=max(abs(dr/baseline[5:12]))
                    reliable=(r[:,10]>1e-10)&(r[:,7]<1e-4)&(r[:,5]<1e-7)
                    print('epsilon mode variant',e,mode,variant,'max residual cond extension+method',*['%.6g'%v for v in r[:,5:8].max(0)])
                    print('mean relative C M, min d, max d, unreliable','%.7g'%r[:,8].mean(),'%.7g'%r[:,9].mean(),'%.7g'%min(r[:,10]),'%.7g'%max(r[:,11]),sum(~reliable))
                    print('mean consistency cubic-error seven gains',*np.round(means,7))
                    print('half95',*np.round(half(r[:,13:22]),7))
                    print('max abs relative pass',round(ae,6),round(re,6),ae<.05 and re<.05 and all(reliable))
                    # Best unconstrained single multiplier of the mean seven-vector.
                    x=means[2:];y=baseline[5:12]
                    b=x@y/(x@x)
                    print('diagnostic fit multiplier and rms mismatch',round(b,7),round(norm(b*x-y)/np.sqrt(7),7))

def layers():
    w=5
    def k(d):
        n=w*(d-1)
        return Q(8,9)*Q(1-2*n+n*(n-1)//2,2**n)
    v=[Q(1)]
    for j in range(1,21):
        assert k(j)>0
        v.append(w*sum(k(i)*v[j-i] for i in range(1,j+1)))
        lower=Q(8*w,9)**j
        assert v[j]>=lower
        if j in (1,5,10,20):
            print('width depth uniform gain lower per-event variance lower',w,j,'%.9g'%float(v[j]),'%.9g'%float(lower),'%.9g'%float(lower**2/(2*w)))
    # Rebuild the same layered poset through explicit ranking.
    U=np.array([(w*j+i,w*j+w-1-i) for j in range(21) for i in range(w)])
    idx,D=kernel(U,.5)
    g=solve_triangular(D,np.eye(len(U)),lower=True)
    y=np.zeros(len(U));y[:w]=1
    assert np.allclose(g@y,np.repeat(np.array(v,float),w),rtol=1e-12)

if __name__=='__main__':
    moments_check()
    layers()
    values=np.array([row for j in range(4) for epsilon in (.5,1/64) for row in moments_host(j,epsilon)])
    assert values.shape==(144,29) and np.isfinite(values).all()
    np.savetxt('clock.dat',values,fmt='%.12g')
    summary(values)
