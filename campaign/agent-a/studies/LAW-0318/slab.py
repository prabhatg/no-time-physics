import numpy as np,sys
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh,expm_multiply
from functools import lru_cache
from staggered import graph
from pathlib import Path
rng=np.random.default_rng(318674)
rho=48
def order(dx,dt,n,b):
    # In the covering space transform the laboratory and its periodic identification together.
    r=(dx+n/2)%n-n/2
    return ((dt+r)*b>0)&((dt-r)/b>0)
def cycle(A):
    if not np.all(A.sum(1)==2):return False
    r={0}
    for _ in A:r.update(np.where(A[list(r)].any(0))[0].tolist())
    return len(r)==len(A)
def sample(n,b):
    x=np.arange(n)+rng.uniform(-.15,.15,n)
    M=rng.poisson(rho*n*1.5)
    y=rng.uniform(0,n,M); t=rng.uniform(0,1.5,M)
    def get(b):
        S=order(y[:,None]-x,t[:,None],n,b)
        k=order(y[:,None]-y,t[:,None]-t,n,b).sum(1)
        return S,k
    S,k=get(b)
    if b!=1:
        S1,k1=get(1);assert np.array_equal(S,S1) and np.array_equal(k,k1)
    stats=[M]
    for h in (12,60,M):
        s=S[(k<=h)&(S.sum(1)==2)].astype(int)
        A=s.T@s>0;np.fill_diagonal(A,False)
        stats.extend([A.sum()/n,int(cycle(A))])
        if h==60:primary=A
    if not cycle(primary):return stats,None,x,S,k
    # Start and choice of orientation are apparatus inputs. Traverse observed edges.
    perm=[0,1] if primary[0,1] else [0,np.flatnonzero(primary[0])[0]]
    while len(perm)<n:
        opts=set(np.flatnonzero(primary[perm[-1]]))-set(perm)
        assert len(opts)==1
        perm.append(opts.pop())
    a=S[:,perm];d=np.roll(a,-1,axis=1)
    w=2*(np.sqrt((a.sum(0)+d.sum(0))/(2*rho))-np.sqrt((a&d).sum(0)/rho))
    assert np.all(w>0)
    # Only after reconstruction compare with hidden coordinates.
    exact=np.diff(np.r_[x,x[0]+n])
    assert perm==list(range(n))
    return stats,(w,np.sqrt(np.mean((w-exact)**2))),x,S,k
@lru_cache(None)
def sector(n,q,cut):
    T,L,mass=graph(n,q,cut)
    i,j=T.nonzero()
    diff=L[i]-L[j]
    assert np.all(np.sum(abs(diff),axis=1)==1)
    return T,L,mass,np.argmax(abs(diff),axis=1)
def ham(n,a,m,q=0,cut=0,g=1):
    T,L,mass,loc=sector(n,q if cut else 0,cut)
    h=T.copy();h.data=-.5/a[loc]
    return h+diags(m*mass+.5*g*g*((L+q)**2@a)),L,mass
def ground(H):
    v=np.ones(H.shape[0])/np.sqrt(H.shape[0]);v[H.diagonal().argmin()]+=1
    z,x=eigsh(H,k=1,v0=v,which='SA',tol=2e-12)
    assert np.linalg.norm(H@x[:,0]-z[0]*x[:,0])<1e-8
    return z[0],x[:,0]
def light(a,cut=3):
    n=len(a);V=a.sum();v=[]
    for q in (0,.25,.5,1):
        H,L,M=ham(n,a,.02-a.mean()/8,q,cut)
        e=ground(H)[0]
        if q==0:
            f=e
            _,p=ground(H-diags(.02*M))
            v.append((n/2-p**2@M)/V)
        else:v.append((e-f)/V)
    assert abs(v[-1])<1e-8
    return v
def heavy(a):
    n=len(a);out=[]
    for m in (1,2):
        H,L,_=ham(n,a[:-1],m)
        e=ground(H)[0]
        for R in range(1,10,2):
            j=min(range(1,n-R,2),key=lambda j:abs(j+R/2-(n-1)/2))
            F=np.zeros(n-1);F[j:j+R]=1
            h,_,_=ham(n,a[:-1],m,F)
            u,p=ground(h)
            out.extend([u-e,(p**2)@(L+F)[:,j:j+R].mean(1)])
    return out
def echo(a):
    n=len(a);a=a[:-1];out=[]
    for g in (.5,1.,2.):
        H,L,_=ham(n,a,.25,g=g)
        e,psi=ground(H)
        left=np.exp(-.5j*e)*psi
        for r in range(1,5):
            F=(np.arange(n-1)<r).astype(int)
            h,_,_=ham(n,a,.25,F,g=g)
            right=expm_multiply(-.5j*h,psi)
            assert abs(np.linalg.norm(right)-1)<1e-10
            # Full partial trace: same matter index and identical flux required.
            bare=left.conj()@(right*np.all(L==L+F,axis=1))
            assert bare==0
            # Chain divergence of the offset equals the opposite charges.
            assert np.array_equal(np.diff(np.r_[0,F,0]),np.eye(n)[0]-np.eye(n)[r])
            out.append(abs(left.conj()@right))
    return out
def score(a):return light(a)+echo(a) if len(a)==8 else heavy(a)
def summarize(label,W):
    A=np.array(W);mu=A.mean(0);se=A.std(axis=0,ddof=1)/np.sqrt(len(A))
    print(label,len(A),'mean',*['%.8f'%v for v in mu])
    print(label,len(A),'se',*['%.8f'%v for v in se])
    return mu,se
if __name__=='__main__':
    raw=[];rows=[]
    for n in (8,12):
        print('regular',n,*['%.8f'%v for v in score(np.ones(n))])
        if n==8:print('cut4',*['%.8f'%v for v in light(np.ones(n),4)])
        maxz=0
        for b in (1,4,16):
            stats=[];vals=[]
            for j in range(24):
                u,a,x,S,k=sample(n,b);stats.append(u)
                raw.append(' '.join([str(n),str(b),str(j),','.join('%.9f'%z for z in x),','.join('%x:%d'%(v,h) for v,h in zip(S@(1<<np.arange(n)),k))]))
                if a is None:continue
                w,err=a
                row=[w.mean(),err,*score(w)]
                vals.append(row);rows.append([n,b,j,*w,*row])
            print('slab count range',n,b,min(u[0] for u in stats),max(u[0] for u in stats))
            X,Y=summarize('geometry%d-%d'%(n,b),stats)
            assert len(vals)>=2
            A,B=summarize('physics%d-%d'%(n,b),vals)
            # Avoid standardizing roundoff on an exact identity.
            if n==8:A[5]=B[5]=0
            X=np.r_[X,A];Y=np.r_[Y,B]
            if b==1:ref,err=X,Y
            else:maxz=max(maxz,max(abs(X-ref)/np.maximum(np.hypot(err,Y),1e-13)))
        print('maxz',n,round(maxz,6))
    raw='\n'.join(raw)+'\n'
    if '--write' in sys.argv:
        Path('shadows.txt').write_text(raw)
        Path('slab.dat').write_text(''.join(' '.join('%.11g'%v for v in r)+'\n' for r in rows))
    assert Path('shadows.txt').read_text()==raw
    saved=Path('slab.dat').read_text().splitlines();assert len(saved)==len(rows)
    for line,r in zip(saved,rows):assert np.allclose(np.fromstring(line,sep=' '),r,atol=1e-9,rtol=2e-8)
