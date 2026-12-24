"""Linear gauge kernel, one-cube rival, and conserved moving sources."""
import numpy as np
from math import pi,sqrt,sin,asin
from scipy.linalg import null_space
def out(k,*v):print(k,*(f'{a:.9g}' for a in v))
def basis(n):
    return np.array([(np.eye(n)[[i]].T@np.eye(n)[[j]]+np.eye(n)[[j]].T@np.eye(n)[[i]])/sqrt(2+2*(i==j)) for i in range(n) for j in range(i,n)])
def ranktest(d):
    n=d+1
    eta=np.diag([-1.]+d*[1.])
    B=basis(n)
    p=np.arange(1.,n+1)
    for light in [0,1]:
        if light:p[0]=np.linalg.norm(p[1:])
        v=eta@p
        def K(h):
            t=np.trace(eta@h)
            return (p@v)*(h-t*eta)-np.outer(p,h@v)-np.outer(h@v,p)+t*np.outer(p,p)+(v@h@v)*eta
        for h in B:
            assert np.linalg.norm(v@K(h))<1e-9
        for u in np.eye(n):
            assert np.linalg.norm(K(np.outer(u,p)+np.outer(p,u)))<1e-9
        rank=np.linalg.matrix_rank([K(h).flatten() for h in B],tol=1e-9)
        physical=len(B)-rank-n
        assert physical==light*(d+1)*(d-2)//2
        out('d shell rank null minus gauge',d,light,rank,len(B)-rank,physical)
def cube(q):
    # Orthonormal basis for the five four-dimensional TT polarizations.
    B=basis(4)
    C=null_space(np.stack([np.r_[h@q,np.trace(h)] for h in B]).T)
    H=np.einsum('ji,jkl->ikl',C,B)
    assert H.shape==(5,4,4)
    def R(i,j,k,l):
        return q[i]*q[k]*H[:,j,l]+q[j]*q[l]*H[:,i,k]-q[i]*q[l]*H[:,j,k]-q[j]*q[k]*H[:,i,l]
    Q=np.zeros((5,5))
    for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        u=R(i,j,k,l)
        Q+=np.outer(R(i,j,i,j),R(k,l,k,l))-2*np.outer(u,u)/3
    Q=(Q+Q.T)/2
    if min(abs(q))>.2:
        V=H/np.outer(q,q)
        b=np.array([V[:,i,i]+V[:,j,j]-2*V[:,i,j] for i in range(4) for j in range(i)])
        target=np.prod(q*q)*(-b.T@b/2+np.outer(b.sum(axis=0),b.sum(axis=0))/6)
        assert np.max(abs(target-Q))<1e-10
    x=q@q
    y=x+.01*np.linalg.eigvalsh(Q)
    assert min(y)>0 and max(y)<4
    return y
def source(w,x,y,v,p):
    # positive contravariant dust stress and covariant difference momentum
    k=np.array([-w,x,y,0])
    sinc=np.sinc(k*np.array([.5,1,1,1])/(2*pi))
    A=np.prod(sinc)**(p+1)
    U=np.array([1.,v,0.,0.])
    T=A*np.outer(U/sinc,U/sinc)
    P=k*sinc
    assert abs(P[1:]@P[1:]-P[0]**2)<1e-11
    assert max(abs(P@T))<1e-12
    bad=A*np.outer(U*sinc,U*sinc)
    e=P[1:3]/np.linalg.norm(P[1:3])
    plus=T[1,1]*e[1]**2/sqrt(2)
    return T[0,0],plus,plus/T[0,0],np.linalg.norm(P@bad)/T[0,0]
if __name__=='__main__':
    for d in range(2,7):ranktest(d)
    winners=[(n,d) for n in range(1,5) for d in range(3,n*n)]
    assert [d for n,d in winners if n==min(winners)[0]]==[3]
    out('corner eigenvalues',*cube(np.ones(4)))
    rng=np.random.default_rng(461)
    trial=np.array([cube(q) for q in rng.uniform(-1,1,(1024,4))])
    out('random extrema 1024',trial.min(),trial.max())
    # basis P2=0 is excluded from energy stability
    for b in [.75,1.,1.25]:
        x,y=0.,1.
        vals=[]
        for _ in range(40):
            vals.append(y)
            x,y=y,(2-4*b)*y-x
        out('b max_abs 40',b,max(abs(np.array(vals))))
    r=source(2*pi/3,3*pi/4,pi/4,8/9,4)
    out('principal T00 plus ratio wrong_div',*r)
    assert abs(r[2]-(sqrt(2)-1)**2/sqrt(2))<1e-12
    for p in [4,6]:
        for t in [1.125*pi,1.25*pi,1.5*pi,1.75*pi,1.875*pi]:
            w=4*asin(sin(t/2)/sqrt(2))
            r=source(w,t,t,w/t,p)
            assert 0<w/t<1 and abs(r[2]-1/sqrt(2))<1e-12
            out('alias p t/pi v w/pi T00 plus ratio wrong_div',p,t/pi,w/t,w/pi,*r)
    # At the selected resonance theta=pi/3 the forced recurrence is exact.
    # Unit cosine force with zero initial y0 and y1.
    for theta in [pi/3,pi/4]:
        x,y=0.,0.
        vals=[x,y]
        for j in range(1,241):
            x,y=y,y-x+np.cos(j*theta)
            vals.append(y)
        out('drive theta/pi peaks over 60 120 240',theta/pi,*[max(abs(np.array(vals[:n+1]))) for n in [60,120,240]])
