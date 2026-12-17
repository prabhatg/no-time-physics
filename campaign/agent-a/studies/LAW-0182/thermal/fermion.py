"""Free Wilson matter and polarization for a scalar source."""
from film import m, normal, K, pi, np, leggauss
from scipy.special import expit
from scipy.linalg import block_diag
nt=12
s1,s2,s3=np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
def modes(W,L):
    n=W-1
    D=np.eye(n,k=1)
    I=np.eye(n)
    k=2*pi*np.arange(L)/L
    y,z=k[:,None,None,None],k[None,:,None,None]
    B=(4+m-np.cos(y)-np.cos(z))*np.eye(2*n)-np.kron(np.eye(2),D+D.T)*.5
    C=np.kron(s1,(D-D.T)/(2j))+np.sin(y)*np.kron(s2,I)+np.sin(z)*np.kron(s3,I)
    A=np.linalg.inv(B)
    Q=np.block([[A,-A@C],[-C@A,B+C@A@C]])
    lam,U=np.linalg.eigh(Q)
    e=np.log(lam)
    assert np.min(lam)>0 and np.max(abs(e+e[...,::-1]))<1e-12
    return e,U,Q
def curvature(e,U,h,q):
    # stable divided difference with degenerate limit
    a,b=np.roll(e,q,axis=0)[:,:,:,None],e[:,:,None,:]
    V=np.roll(U,q,axis=0).conj().swapaxes(-1,-2)@(U*h[:,None])
    W=abs(V)**2
    distinct=abs(a-b)>1e-9
    th=np.where(distinct,np.tanh((a-b)/2),1.)
    vac=((a>0)*1.-(b>0)*1.)/(2*th)
    full=np.where(distinct,(expit(nt*a)-expit(nt*b))/(2*th),nt*expit(nt*a)*expit(-nt*a))
    total=lambda z: np.sum(z*W)/len(e)**2
    assert full.min()>-1e-12 and vac.min()>-1e-12
    return total(full),total(vac)
def finite(Q,h,q):
    L=len(Q)
    S=np.roll(np.eye(L),q,axis=0)
    G=np.kron((S+S.T)/(np.sqrt(2) if q else 2),np.diag(h))
    d,O=np.linalg.eigh(G)
    def pressure(x):
        D=(O*np.exp(x*d/2))@O.T
        A=np.stack([block_diag(*Q[:,j]) for j in range(L)])
        lam=np.linalg.eigvalsh(D@A@D)
        return np.sum(np.logaddexp(0,nt*np.log(lam)))/(nt*L**2)
    dt=.001
    return (pressure(dt)-2*pressure(0)+pressure(-dt))/dt**2
def bulk(N):
    k,w=leggauss(N)
    k=(k+1)*pi/2
    def total(x):
        return x[:,None,None]+x[None,:,None]+x[None,None,:]
    B=1+m+total(1-np.cos(k))
    E=2*np.arcsinh(.5*np.sqrt(((B-1)**2+total(np.sin(k)**2))/B))
    return 4*nt*np.einsum('i,j,k,ijk',w/2,w/2,w/2,expit(nt*E)*expit(-nt*E))
if __name__=='__main__':
    base=bulk(64)
    print('bulk chi %.10g resolution delta < 1e-10 %s'%(base,abs(1-bulk(40)/base)<1e-10))
    for W in (2,3,4):
        n=W-1
        h=np.tile(np.sqrt(2/W)*np.sin(pi*np.arange(1,W)/W),4)
        for L in (4,6,32,64):
            e,U,Q=modes(W,L)
            f=expit(-nt*abs(e))
            heat=np.sum(abs(e)*f)/L**2
            chi=nt*np.sum(f*(1-f))/(L**2*n)
            a,b=curvature(e,U,np.ones(4*n)/np.sqrt(n),0)
            assert abs(a-chi)<1e-12 and abs(b)<1e-12
            print('W L',W,L,'gap %.8f u/area %.6g chi %.6g ratio %.6g <.01'%(abs(e).min(),heat,chi,chi/base),chi/base<.01)
            for q in (0,1):
                full,vac=curvature(e,U,h,q)
                d=4*np.sin(pi*q/L)**2+normal(W)[0]
                print(' q',q,'total %.7g vacuum %.7g thermal %.7g total/Kd %.7g'%(full,vac,full-vac,full/(K*d)))
                if L==4:
                    err=abs(finite(Q,h,q)-full)
                    print(' finite error < 1e-6',bool(err<1e-6))
                    assert err<1e-6
