from model import *
from itertools import combinations
from scipy.linalg import eigh
from functools import lru_cache
@lru_cache(None)
def data(n):
    bits,masks,L,m=__import__('staggered').sector(n,n//2)
    return [tuple(((x&bits)>0).astype(int)) for x in masks],L[:,:-1]
def plus(n,i,theta):
    X,L=data(n);Y,M=data(n+2)
    loc={w:j for j,w in enumerate(Y)}
    V=np.zeros((len(Y),len(X)))
    s=(-1)**i
    for j,x in enumerate(X):
        for k,a in enumerate((np.cos(theta),np.sin(theta))):
            bit=(1+s)//2 if k==0 else (1-s)//2
            y=x[:i+1]+(bit,1-bit)+x[i+1:]
            z=loc[y];V[z,j]=a
            assert np.array_equal(M[z],np.r_[L[j,:i+1],L[j,i]-k*s,L[j,i:]])
    assert np.allclose(V.T@V,np.eye(len(X)))
    return V
def vol(a):return (np.r_[0,a]+np.r_[a,0])/2
def H(a,q):
    T,L,_=graph(len(a)+1,0,0);i,j=T.nonzero()
    v=vol(a);B=.5/np.sqrt(v[:-1]*v[1:])
    T.data=-B[np.argmax(abs(L[i]-L[j]),axis=1)]
    D=L+q-.25*(-1.)**np.arange(len(a))
    return T.toarray()+np.diag((D**2)@a/2)
for n in (2,4,6,8):
    a=np.ones(n-1);i=n//2-1
    b=np.r_[a[:i],np.ones(3)/3,a[i+1:]]
    U,V=[plus(n,i,r) for r in (0,np.pi/4)]
    Y,T=data(n+2);X,L=data(n)
    for q in (0,.25):
        h=H(a,q);g=H(b,q)
        z,S=eigh(h);w,P=eigh(g)
        x=S[:,0];y=P[:,0]
        if x.sum()<0:x=-x
        if y.sum()<0:y=-y
        # Best inserted pair state conditioned only on old flux: optimize each independently.
        W=np.sqrt(2)*V-U
        amp=0
        for f in set(L[:,i]):
            mask=L[:,i]==f
            amp+=np.hypot(y@U[:,mask]@x[mask],y@W[:,mask]@x[mask])
        p=x**2@np.array([k[0]!=k[-1] for k in X])
        r=y**2@np.array([k[0]!=k[-1] for k in Y])
        bound=(np.sqrt(p*r)+np.sqrt(max(0,1-p)*max(0,1-r)))**2
        assert amp**2<=bound+1e-10
        m=np.array([t[i] for t in X])
        mask=(m[:,None]!=m)&(h!=0)
        other=np.array([t[i+1] for t in X]);mask&=other[:,None]!=other
        assert np.max(abs((V.T@g@V)[mask]))<1e-10
        print('n q sea balanced best exterior excess gap',n,q,*('%.10f'%t for t in [(y@U@x)**2,(y@V@x)**2,amp**2,bound,(V@x)@g@(V@x)-w[0],w[1]-w[0]]))
n=4;t=np.pi/4
A=plus(n+2,4,t)@plus(n,0,t)
B=plus(n+2,0,t)@plus(n,2,t)
assert np.allclose(A,B)
C=plus(n+2,0,t)@plus(n,0,t)
D=plus(n+2,1,t)@plus(n,0,t)
print('disjoint nested norm and column overlap',np.linalg.norm(A-B),np.linalg.norm(C-D,2),C[:,0]@D[:,0])
# Imaginary oriented hopping makes the effective sign consistent at zero.
def pencil(a,z,edge=False):
    v=vol(a)
    t=.5/a if edge else .5/np.sqrt(v[1:]*v[:-1])
    return z*np.eye(len(v))+1j*(np.diag(t,1)-np.diag(t,-1))
def elim(K,ids):
    keep=np.delete(np.arange(len(K)),ids)
    ix=np.ix_
    return K[ix(keep,keep)]-K[ix(keep,ids)]@np.linalg.solve(K[ix(ids,ids)],K[ix(ids,keep)])
a=np.array([.8,1.4,.6]);b=np.array([.8,.19,.35,.11,.26,.49,.6])
for edge in (False,True):
    def sch(z):
        M=pencil(b,z,edge);K=elim(M,[2,3,4,5])
        for first in [[2,3],[3,4],[4,5]]:
            assert np.linalg.norm(K-elim(elim(M,first),[2,3]))<1e-10
        return K
    M=sch(0)
    h=1e-5
    Z=(sch(h)-sch(-h))/(2*h)
    assert np.max(abs(Z-np.diag(Z.diagonal())))<1e-10
    root=np.diag(1/np.sqrt(Z.diagonal().real))
    errors=[np.linalg.norm(root@sch(t)@root-pencil(a,t,edge)) for t in (0,.01,.02,.04,.08)]
    print('edge rule',edge,'Schur errors',*('%.9f'%r for r in errors))
