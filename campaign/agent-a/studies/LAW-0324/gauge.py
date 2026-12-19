"""Open static controls adapted from LAW-0323. Conformal electric quench."""
from order import *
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
def setup(n):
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
    return H,step/2*sum(Cas[:-1]),Cas[-1]
def abelian(n):
    T,L,_=graph(n,0,0)
    h=np.sqrt(2)/n
    return -T/(2*h),diags(((L-.25*(-1.)**np.arange(n-1))**2).sum(1)*h/2),None
def test(n,fn):
    T,V,C=fn(n);H=T+V
    v=np.random.default_rng(324700+n).normal(size=H.shape[0])
    E,Q=eigsh(H,k=2,which='SA',v0=v,tol=1e-12)
    x=Q[:,0];H=H-E[0]*eye(len(v))
    if C is not None:assert np.linalg.norm(C@x)<1e-7
    if C is not None:print("first level Casimir",fmt(Q[:,1]@(C@Q[:,1])))
    z=2*(V@x);z-=x*(z@x)
    var=z@z
    q=z/np.sqrt(var);B=[];a=[];b=[]
    for j in range(64):
        B.append(q)
        p=H@q
        a.append(q@p)
        for t in B:p-=t*(t@p)
        if j==63 or np.linalg.norm(p)<1e-9:break
        b.append(np.linalg.norm(p));q=p/b[-1]
    f,U=eigh_tridiagonal(a,b);p=var*U[0]**2
    def weight(f):return f*.9**2*np.sinc(f*.9/(2*np.pi))**2
    wk=p@weight(f)
    gap=E[1]-E[0]
    eps=.001
    # Evaluate both switch energies on the evolved state; no excited-state fit
    y=expm_multiply(-.9j*(H+2*eps*V),x)
    signal=2/eps*(x@ (V@x)-np.vdot(y,V@y).real)
    assert abs(signal-np.vdot(y,H@y).real/eps**2)<1e-7
    assert abs(p.sum()-var)<1e-10 and abs(f@p-z@(H@z))<1e-8
    empty=expm_multiply(-.9j*T,x)
    assert abs(np.vdot(empty,T@empty)-x@(T@x))<1e-9
    print(fn.__name__,n,len(x),'gap var first_fraction spectral actual relative gap_error',fmt(gap,var,(z@Q[:,1])**2/var,wk,signal,signal/wk-1,var*weight(gap)/wk-1))
    save('%s%d.dat'%(fn.__name__,n),np.c_[f,p])
if __name__=='__main__':
    for n in (6,8):
        for fn in (abelian,setup):test(n,fn)
