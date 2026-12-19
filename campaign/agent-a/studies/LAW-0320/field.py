"""All inverse/augmentation data are built in neutral energy coordinates."""
import numpy as np
from scipy.linalg import eigh
from staggered import graph,sector
from functools import lru_cache
import host
@lru_cache(None)
def setup(n):
    T,F,M=graph(n,0,0)
    X=F-.25*(-1.)**np.arange(n-1)
    i,j=T.nonzero()
    b=np.argmax(abs(F[i]-F[j]),1)
    return X,M,i,j,b
def make(a,m):
    X,M,i,j,b=setup(len(a)+1)
    v=(np.r_[0,a]+np.r_[a,0])/2
    H=np.diag(m*M+.5*(X**2@a))
    H[i,j]=-.5/np.sqrt(v[b]*v[b+1])
    return H,X,X@a
def split(a,n):
    p={6:[1],8:[1/3]*3,10:[1/3,1/9,1/9,1/9,1/3]}[n]
    return np.r_[a[:2],a[2]*np.array(p),a[3:]]
def labs(seed=320677):
    host.rng=np.random.default_rng(seed)
    yield 0,0,0,np.ones(6),np.ones(6)
    for boost in (1,4,16):
        for j in range(12):
            st,w,x,*_=host.sample(6,boost)
            if w is None:
                print('rejected',boost,j,st[0]);continue
            yield boost,j,st[0],w[0],np.diff(np.r_[x,x[0]+6])
def target(H,d,q,L):
    e,u=eigh(H+np.diag(q*d),driver='evd')
    return e,u,e[1]-e[0],q+(u[:,0]**2)@d/L
def subspace(e,D,k,num):
    U=np.eye(len(e),k)
    if num:
        d=D[k:,:2]
        r=d/(e[k:,None]-e[:2])
        R=r if num==2 else np.column_stack([r,d])
        u,s,_=np.linalg.svd(R,full_matrices=False)
        u=u[:,s>s[0]*1e-11]
        U=np.column_stack([U,np.vstack([np.zeros((k,len(u.T))),u])])
    return U
def project(v,x):
    return v.T@(x[:,None]*v)
def leakage(e,u,k,t):
    z=u@(np.exp(-1j*t*e)*u[0,:])
    return (abs(z[k:])**2).sum()
def rowset(a,m,n,time,qvals=(.13,.37),ks=(2,20)):
    L=sum(a);assert abs(sum(split(a,n))-L)<1e-10
    hc,xc,dc=make(a,m)
    H,X,d=make(split(a,n),m)
    e,v=eigh(H,driver='evd')
    D=project(v,d)
    # kinetic double commutator sum, f-sum with factor one half
    val=-.5*v[:,0]@(H*(d[:,None]-d)**2)@v[:,0]
    assert abs(val-D[:,0]**2@(e-e[0]))<1e-9
    for q in qvals:
        E,V,g,f=target(H,d,q,L)
        _,_,cg,cf=target(hc,dc,q,L)
        # q²L/2 cancels in time probabilities and gaps
        y=V.T@v[:,0]
        Ework=E-e[0]+q*q*L/2
        mean=y**2@Ework
        assert abs(mean-q*D[0,0]-q*q*L/2)<1e-9
        assert abs(y**2@(Ework-mean)**2-q*q*np.sum(D[1:,0]**2))<1e-9
        for k in ks:
            w=D[k:,0]**2;z=e[k:]-e[0]
            mu=w.sum();m1=w@z;inv=w@(1/z)
            low=mu**2/m1
            assert low<=inv+1e-10 and inv<=mu/z[0]+1e-10
            prob=leakage(E,v.T@V,k,time)
            for plus in (0,2,4):
                U=subspace(e,D,k,plus)
                A=project(U,e);B=U.T@D@U
                b,r=eigh(A+q*B,driver='evd')
                gap=b[1]-b[0];field=q+r[:,0]@B@r[:,0]/L
                vp=v@U
                x=project(vp,X[:,0]);y=project(vp,X[:,-1]);comm=x@y-y@x
                # Norm bounds and low transition element.
                c=np.linalg.norm(comm,2)
                miss=np.sum(D[1:,0]**2)-np.sum(B[1:,0]**2)
                assert abs(miss-(mu if not plus else 0))<1e-8 if plus!=2 else miss>=-1e-9
                if plus:
                    for j in (0,1):
                        beta=B[k:,j]
                        u=beta@np.linalg.solve(A[k:,k:]-e[j]*np.eye(len(beta)),beta)
                        assert abs(u-(D[k:,j]**2)@(1/(e[k:]-e[j])))<1e-8
                pp=leakage(b,r,k,time)
                assert np.all(b[:2]>=E[:2]-1e-9)
                yield [n,m,q,k,plus,len(b),g,f,prob,abs(cg-g),abs(cf-f),abs(gap-g),abs(field-f),abs(pp-prob),c,abs(comm[0,1]),mu,low,inv,miss,gap,field,pp]
def save(name,rows):
    import sys
    if '--write' in sys.argv:np.savetxt(name,rows,fmt='%.11g')
    assert np.allclose(rows,np.loadtxt(name),rtol=2e-8,atol=2e-10)
def summarize(a):
    print('n m q k plus N gap field leak comm transition omitted bound actual missed coarseG coarseF (medians) then SE on means of first 4')
    maxz=0
    for n,m,q,k,p in sorted(set(map(tuple,a[:,3:8]))):
        y=a[(a[:,3:8]==[n,m,q,k,p]).all(1)&(a[:,0]>0)]
        t=y[:,[14,15,16,17,18,19,20,21,22,12,13]]
        se=t.std(0,ddof=1)/len(t)**.5
        print(n,m,q,k,p,len(t),*('%.8g'%v for v in [*np.median(t,0),*se[:4]]))
        stats=[]
        for h in (1,4,16):
            z=t[y[:,0]==h,:3]
            stats.append((z.mean(0),z.std(0,ddof=1)/np.sqrt(len(z))))
        for u,s in stats[1:]:
            maxz=max(maxz,*list(abs(stats[0][0]-u)/np.maximum(np.hypot(stats[0][1],s),1e-10)))
    print('max boost z',round(maxz,6))
    for n in (8,10):
        for m in (.02,1):
            z=a[(a[:,3:8]==[n,m,.13,20,4]).all(1)&(a[:,0]>0)]
            print('mean SE max',n,m,*('%.9g'%v for col in z[:,[14,15,16,17,18,19,20,21]].T for v in [col.mean(),col.std(ddof=1)/len(col)**.5,col.max()]))
if __name__=='__main__':
    rows=[]
    for b,j,M,a,_ in labs():
        for m in (.02,1):
            for n in (8,10):
                rows.extend([[b,j,M,*r] for r in rowset(a[:-1],m,n,288/(48*sum(a)))])
    save('field.dat',rows)
    a=np.array(rows)
    print('nonuniform rows count range',sum(a[:,0]>0),min(a[a[:,0]>0,2]),max(a[:,2]))
    summarize(a)
