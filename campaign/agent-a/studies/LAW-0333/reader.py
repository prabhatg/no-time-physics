"""Only inputs are causal comparisons, an order matrix-vector oracle and inner flags."""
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

def host(D,mask):
    N=len(mask)
    op=LinearOperator((N,N),lambda v:-D(D(v)),dtype=float)
    k=int(5.5*np.sqrt(N))//2*2
    l,V=eigsh(op,k=k,which='LA',tol=3e-13,v0=np.random.default_rng(31).normal(size=N))
    sig=np.sqrt(l.clip(0))
    assert sig[0]<np.sqrt(N)/(4*pi)
    return sig,V,V.T@D(V)
def restriction(vals,mask,z):
    s,V,J=vals
    k=(s>=z*np.sqrt(len(mask))/(4*pi)).sum()
    assert k%2==0
    B,R=np.linalg.qr(V[mask,-k:],mode='reduced')
    M=R@J[-k:,-k:]@R.T
    M=(M-M.T)/2
    l,U=eigh(-M@M,driver='evd')
    P=U[:,l>=z*z*mask.sum()/(16*pi*pi)]
    assert P.shape[1]%2==0
    return B@P,P.T@M@P,P.T@((R*s[-k:])@R.T/2)@P,k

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
    # Rank-one Hamiltonian rival exactly preserves calibration and commutator.
    F=P.T@X
    Q=np.linalg.qr(F[:,:3],mode='reduced')[0]
    w=F[:,3]-Q@(Q.T@F[:,3]); w/=norm(w)
    R=np.outer(M@w,w)
    assert norm(R@M+M@R.T)<1e-8 and norm(R@F[:,:3])<1e-8
    attack=norm(R@F[:,3])/norm(Y[:,3])
    mid=abs(t)+abs(x)<.8
    t,x,Y,H=t[mid],x[mid],Y[mid],H[mid]
    one=np.ones(len(t))
    fit=lambda X,y:lstsq(X,y,rcond=None)[0]/pi
    co=[*fit(np.c_[one,x*x,t*t],Y[:,0]),*fit(np.c_[one,x,x**3,x*t*t],Y[:,1]),*fit(np.c_[one,t,t**3,t*x*x],Y[:,2]/2)]
    center=lambda a:a-a.mean(0)
    raw=norm(Y-H,axis=0)/norm(H,axis=0)
    err=norm(center(Y-H),axis=0)/norm(center(H),axis=0)
    assert max(map(abs,local(t,x,H+[3.,-2.,1.,0.],H)))<1e-10
    assert local(t,x,H+np.outer(t*x,[1,0,0,0]),H)[0]>1e-4
    return [*meta,*co,*err,*raw,*local(t,x,Y,H),attack]

def detector(f):
    a=f[np.lexsort((f,abs(f-1)))[:3]]
    q=np.exp(-a); b=q/(1-q)
    F=np.prod(b);B=np.prod(1+b)
    assert abs(F/B/np.exp(-sum(a))-1)<1e-9
    assert abs(np.prod(b[:2])/np.prod(1+b[:2])/np.exp(-sum(a[:2]))-1)<1e-9
    eps=np.prod(q*(1-q))
    eps3=np.prod((1-q)**3*np.minimum(1,3*q))
    def ratio(d):return (F+d)/(B+d)
    # Alternate perturbation, normalized bounded sign of the total color occupation.
    def deviation(z):
        p=(1-z)**3; m=0; S=p; short=0.
        while S<.5:
            short+=S;m+=1;p*=z*(m+2)/m;S+=p
        return (3*z/(1-z)-m+2*short)/3
    big=np.prod([deviation(z) for z in q])
    return [*a,np.prod(q[:2]),F,B,F/B,eps,ratio(eps),eps3,ratio(eps3/27),big,ratio(big)]
