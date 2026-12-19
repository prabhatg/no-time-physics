from base import *
from scipy.linalg import solve_triangular
from scipy.special import k0
from scipy.stats import sem
from itertools import product
from flint import arb,ctx
def state(u,v,m):
    n=len(u)
    C=np.triu(v[:,None]<v,1).astype(float)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,C*.5)
    D=K-K.T
    e,Q=np.linalg.eigh(D.T@D)
    W=((Q*np.sqrt(e.clip(0)))@Q.T)/2
    return W,D
def single(W,D,g):
    return (1-np.exp(-2*g*g*np.diag(W))*np.prod(np.cos(2*g*g*np.triu(D,1)),axis=0))/2
def moment(W,D,g,J):
    if not len(J):return 1.
    A=np.triu(D,1)[:,J].copy();A[J]=0
    b=W[np.ix_(J,J)]
    return np.mean([np.exp(-2*g*g*(s@b@s))*np.prod(np.cos(2*g*g*A@s)) for s in np.array(list(product([-1,1],repeat=len(J))))])
def joint(W,D,g,J):
    A=np.array(list(product([0,1],repeat=len(J))))
    z=[moment(W,D,g,J[s.astype(bool)]) for s in A]
    q=(-1.)**(A@A.T)@z/len(A)
    assert min(q)>-1e-9 and abs(q.sum()-1)<1e-9
    assert np.allclose(q@A,single(W,D,g)[J])
    return A,q
def center(u,v,W,m):
    i,j=np.where(np.triu(v[:,None]>v,1))
    d=u[j]-u[i];b=v[i]-v[j]
    y=m*np.sqrt(2*d*b)
    good=(abs((u[i]+u[j])/2-.5)<.08)&(abs((v[i]+v[j])/2-.5)<.08)&(abs(np.log(d/b))<.5)&(y<2)
    idx=(10*y[good]).astype(int)
    def bin(a):return np.bincount(idx,weights=a,minlength=20)
    return np.array([bin(np.ones(len(idx))),bin(W[i[good],j[good]]),bin(k0(y[good])/(2*pi))])
def trial(n,rng,g=.45):
    u=np.sort(rng.random(n));v=rng.random(n)
    W,D=state(u,v,2)
    a=single(W,D,g)
    pairs=np.argwhere(np.triu(v[:,None]>v,1))
    cov=[]
    for i,j in pairs[rng.integers(len(pairs),size=40)]:
        z=moment(W,D,g,[i,j]);cov.append((z-(1-2*a[i])*(1-2*a[j]))/4)
        E=D.copy();E[i,:]=0;E[:,i]=0
        # fixed free field and switch at i suppressed
        assert E[i,j]==0 and D[i,j]==0
    i,j=pairs[0]
    E=D.copy();E[i,:]=0;E[:,i]=0
    assert abs(a[j]-single(W,E,g)[j])<1e-13
    b=single(W,D,g/np.sqrt(n))
    stats=[a.mean(),a.sum(),b.mean(),b.sum(),np.mean(cov),g*g*np.trace(W)/n,np.trace(W)/n]
    return stats,center(u,v,W,2),center(u,v,state(u,v,4)[0],4)
def score(n):
    rng=np.random.default_rng(325600+n)
    data=[trial(n,rng) for _ in range(16)]
    A=np.array([a[0] for a in data]);save('meters%d.dat'%n,A)
    print(n,'frac count weakfrac weakcount cov injected per event diag SE',fmt(*A.mean(0),*sem(A)),flush=True)
    for j in [1,2]:
        B=np.array([a[j] for a in data]);save('center%d-%d.dat'%(n,j),B.reshape(-1,20))
        def stat(a,b):
            r=a.sum(0);s=b.sum(0)
            w=12*pi**2*.1*((np.arange(20)+.5)/10)**3
            return (w*r[1:]*s[1:]/(r[0]*s[0]).clip(1)).sum(1)
        p=stat(B[:8],B[8:])
        s=sum(7*np.array([stat(np.delete(a,i,0),b) for i in range(8)]).var(0) for a,b in [(B[:8],B[8:]),(B[8:],B[:8])])
        print(n,'mL',2*j,'bins SJ continuum SE',sum(B[:8,0].sum(0)*B[8:,0].sum(0)>0),fmt(*p,*np.sqrt(s)),flush=True)
def patch():
    # Four interior records, with a two-site spacelike pair
    u=(np.arange(12)+.5)/12;v=(np.array([1,0,3,2,4,6,5,7,9,8,11,10])+.5)/12
    W,D=state(u,v,2)
    J=np.arange(4,8)
    A,q=joint(W,D,.45,J);r=np.bincount(A.sum(1),weights=q)
    return W,D,J,A,q,r
if __name__=='__main__':
    W,D,J,A,q,r=patch()
    save('patch.dat',np.c_[A,q])
    z,U=np.linalg.eigh(1j*D)
    print('patch P(r) mean Hrecord nats SJ',fmt(*r,q@A.sum(1),-xlogy(q,q).sum(),entropy((U[J[0]:J[-1]+1][:,z>=np.sqrt(len(W))/(4*pi)]*z[z>=np.sqrt(len(W))/(4*pi)])@U[J[0]:J[-1]+1][:,z>=np.sqrt(len(W))/(4*pi)].conj().T,np.isin(np.arange(len(W)),J))))
    ctx.prec=160
    t=arb(9)/20
    # Two comparable vertices, massless. Re W=I/4.
    p=(1-(-t*t/2).exp())/2
    print('two-site Arb probabilities',p.str(14),((1-(-t*t/2).exp()*(t*t).cos())/2).str(14))
    for n in (100,200,400,800):score(n)
