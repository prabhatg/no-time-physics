"""Open static controls adapted from LAW-0323. Conformal electric quench."""
from ring import *
from itertools import combinations
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.linalg import eigh_tridiagonal
def sector(n,particles,first=0):
    bits=1<<np.arange(n)
    masks=np.arange(2**n)
    masks=masks[np.array([i.bit_count()==particles for i in range(2**n)])]
    occ=(masks[:,None]&bits!=0).astype(int)
    sign=(-1)**(np.arange(n)+first)
    sea=(1-sign)//2
    return bits,masks,np.cumsum(occ-sea,axis=1),(occ-sea)@sign
def graph(n,q,cut,first=0,charge=0):
    bits,masks,L,mass=sector(n,n//2+charge,first)
    if cut:
        choose=np.arange(-cut-n//2-1,cut+n//2+2)
        j,k=np.where(abs(L.sum(1)[:,None]+n*(choose[None,:]+q))<=cut*n)
        w=choose[k];L=L[j]+w[:,None];masks=masks[j];mass=mass[j]
        assert (L[:,-1]==w).all()
    else:
        w=np.zeros_like(masks);L=L[:,:-1]
    code=masks+w*2**n
    a=np.argsort(code);tab=code[a]
    r=[];s=[]
    for i in range(n if cut else n-1):
        l=(i+1)%n
        # hop i to l, L_i decreases by one, number unchanged
        u=np.flatnonzero((masks&bits[i]!=0)&(masks&bits[l]==0))
        dest=(masks[u]^bits[i]^bits[l])+(w[u]-int(l==0))*2**n
        h=np.searchsorted(tab,dest).clip(max=len(tab)-1)
        ok=(tab[h]==dest)
        v=a[h[ok]];u=u[ok]
        assert (L[u,i]-L[v,i]==1).all()
        assert (np.abs(L[u]-L[v]).sum(1)==1).all()
        r.append(u);s.append(v)
    r=np.concatenate(r);s=np.concatenate(s)
    T=coo_matrix((np.ones(len(r)),(r,s)),shape=(len(code),len(code))).tocsr()
    return T+T.T,L,mass
def setup(n,W):
    h=n//2
    masks=[sum(1<<i for i in t) for t in combinations(range(n),h)]
    index={x:j for j,x in enumerate(masks)};d=len(masks)
    bits=(np.array(masks)[:,None]>>np.arange(n))%2
    def hop(i,j):
        b=np.where((bits[:,i]==0)&(bits[:,j]==1))[0]
        a=[index[masks[k]^(1<<i)^(1<<j)] for k in b]
        signs=(-1.)**bits[b,min(i,j)+1:max(i,j)].sum(1)
        return coo_matrix((signs,(a,b)),shape=(d,d)).tocsr()
    u=np.repeat(bits,d,axis=0);v=np.tile(bits,(d,1))
    z=(u-v).cumsum(1)/2
    singles=(u!=v).cumsum(1)
    Cas=[];flip=0
    for j in range(n):
        for i in range(j):
            T=hop(i,j)
            op=kron(T,T.T,format='csr')
            flip=flip-op-op.T
        c=diags(z[:,j]**2+.5*singles[:,j],format='csr')+flip
        Cas.append(c)
    assert np.linalg.norm((Cas[0]@Cas[0]-.75*Cas[0]).data)<1e-12
    H=sum(hop(i,i+1) for i in range(n-1))
    H=H+H.T
    step=np.sqrt(2)/n
    H=-(kron(H,eye(d),format='csr')+kron(eye(d),H,format='csr'))/(2*step)
    return H,step/2*sum(w*q for w,q in zip(W,Cas[:-1])),Cas[-1],u+v
def abelian(n,W):
    T,L,_=graph(n,0,0)
    h=np.sqrt(2)/n
    return -T/(2*h),diags(((L-.25*(-1.)**np.arange(n-1))**2)@W*h/2),None,((np.array(sector(n,n//2)[1])[:,None]& (1<<np.arange(n)))>0).astype(int)
from scipy.optimize import brentq
def check(fn,n,a):
    h=np.sqrt(2)/n
    phase=2*pi*np.arange(1,n)/n
    L=1+a*np.cos(phase);scale=1-.75*a*np.cos(phase)
    R=L/scale;W=L*scale
    T,V,C,occ=fn(n,W)
    D=occ@((1+a*np.cos(2*pi*(np.arange(n)+.5)/n))*(-1.)**np.arange(n))
    T=T.tocoo();idx=np.minimum(np.argmax(occ[T.row]!=occ[T.col],axis=1),n-2)
    assert np.all(abs(occ[T.row]-occ[T.col]).sum(1)==2)
    def hop(j):
        p=idx==j
        return coo_matrix((T.data[p],(T.row[p],T.col[p])),shape=T.shape).tocsr()
    B=[hop(j) for j in range(n-1)]
    A=sum(b*r for b,r in zip(B,R))
    v=np.random.default_rng(325000+n).normal(size=len(D))
    def ground(m):
        H=A+V+diags(D*m)
        E,Q=eigsh(H,k=2,which='SA',v0=v,tol=1e-12)
        assert np.max(abs(H@Q-Q*E))<1e-7
        return E[1]-E[0],Q[:,0],H
    gap,x,H=ground(.3)
    c=np.array([-x@(b@x) for b in B])
    assert min(c)>0
    def kick(delta):
        ang=occ@np.r_[0,np.cumsum(delta)]
        y=x*np.exp(1j*ang)
        assert abs(np.vdot(y,V@y)-x@(V@x))<1e-8
        if C is not None:assert np.linalg.norm(C@y)<1e-7
        g=np.vdot(y,H@y).real-x@(H@x)
        assert abs(g-(R*c)@(1-np.cos(delta)))<1e-9
        return g
    unit=.3
    measured=np.array([kick(d*unit) for d in np.eye(n-1)])/(c*(1-np.cos(unit)))
    delta=.12+.03*np.cos(phase)
    work=kick(delta)
    # independently, spectral expansion of a number twist and field energy
    theta=occ@np.r_[0,np.cumsum(delta)]
    y=x*theta
    sumrule=y@(H@y)-(x@(H@x))*(y@y)
    assert abs(sumrule-.5*(R*c)@(delta**2))<1e-8
    assert abs(work-(measured*c)@(1-np.cos(delta)))<1e-7*work
    grid=[ground(m)[0] for m in [0,.1,.2,.4,.5]]
    root=brentq(lambda m:ground(m)[0]-gap,.2,.4) if (grid[2]-gap)*(grid[3]-gap)<0 else -1
    # independent source-specimen perturbation of electric term through one link
    j=n//2-1;z=np.eye(n-1)[j]
    J=fn(n,z)[1];vac=x@(J@x)
    energies=[eigsh(H+d*W[j]*J,k=1,which='SA',v0=v,tol=1e-12,return_eigenvectors=False)[0] for d in [-1e-4,1e-4]]
    ratio=(energies[1]-energies[0])/(2e-4*vac)
    print(fn.__name__,n,a,'gap bracket inferred mass work weak sharp Rerr Wcenter err',fmt(gap,*grid,root,work,sumrule,R@c,np.max(abs(R-measured)),ratio,ratio-W[j]))
    return [gap,*grid,root,work,sumrule,R@c,*c,*measured]
if __name__=='__main__':
    for n in (6,8):
        data=[check(fn,n,a) for fn in (abelian,setup) for a in [0,.2]]
        save('fields%d.dat'%n,np.array(data))
