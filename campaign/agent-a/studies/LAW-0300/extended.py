"""Exploratory larger strip. Factor each fixed-occupation block into four Fock spaces."""
from edge import *
from scipy.sparse.linalg import LinearOperator
from functools import lru_cache
def blocks(L,key):
    m=2*L-1
    counts=sectors(L)[key]
    b=np.arange(1<<m)
    sets=[b[np.bitwise_count(b)==n] for n in range(m+1)]
    def spec(n):return tuple(len(sets[j]) for j in n)
    ix={};size=0
    for n in counts:
        h=int(np.prod(spec(n)))
        ix[n]=slice(size,size+h);size+=h
    @lru_cache(None)
    def site(i,k):
        x=sets[k]
        A=np.zeros((len(x),len(x)),complex)
        for p in range(1,L):
            A+=np.diag(v[i]*np.sin(2*np.pi*p/L)*((x>>(L+p-1))&1))
        for g,w,(l,r0) in (a for a in generators(L) if not a[0]):
            if (l-1)//m!=i:continue
            a=1<<((l-1)%m);c=1<<((-r0-1)%m)
            j=np.where((x&(a|c))==c)[0]
            y=x[j]^c;h=np.searchsorted(x,y^a)
            z=w*(-1.)**np.bitwise_count(y&((a-1)^(c-1)))
            A[h,j]+=z;A[j,h]+=z.conj()
        return coo_matrix(A).tocsr()
    ops=[]
    for n in counts:
        for g,w,word in generators(L):
            if g==0:continue
            nn=list(n);sg=1
            a=[sets[k].copy() for k in n]
            signs=[np.ones(len(y),dtype=np.int8) for y in a]
            for t in word[::-1]:
                i,j=divmod(abs(t)-1,m); mask=1<<j
                sg*=(-1)**sum(nn[:i]);nn[i]+=1 if t>0 else -1
                signs[i][((a[i]&mask)!=0)!=(t<0)]=0
                signs[i]*=(1-2*(np.bitwise_count(a[i]&(mask-1))%2).astype(np.int8))
                a[i]^=mask
            nn=tuple(nn)
            if nn not in ix: continue
            col=row=np.array([0]);val=np.array([sg])
            for i,s in enumerate(signs):
                j=np.where(s)[0]
                col=(col[:,None]*len(s)+j).ravel()
                row=(row[:,None]*len(sets[nn[i]])+np.searchsorted(sets[nn[i]],a[i][j])).ravel()
                val=(val[:,None]*s[j]).ravel()
            ops.append((row+ix[nn].start,col+ix[n].start,val))
    def mul(x):
        out=np.zeros_like(x,dtype=complex)
        for n in counts:
            y=x[ix[n]].reshape(spec(n))
            for i,k in enumerate(n):
                z=(site(i,k)@y.reshape(len(sets[k]),-1)).reshape(y.shape)
                out[ix[n]].reshape(spec(n))[:]+=np.transpose(z,np.roll(np.arange(4),i))
                y=np.moveaxis(y,0,-1)
        for a,c,s in ops:
            out[a]+=7*s*x[c];out[c]+=7*s*x[a]
        return out
    return LinearOperator((size,size),matvec=mul,dtype=complex)
for L in [3,4]:
    for key in [(1,-2),(0,0)]:
        A=blocks(L,key);n=A.shape[0]
        x=np.random.default_rng(1300).normal(size=n)
        if L==3:
            h,b=build(L,states(L,sectors(L)[key]))
            ref=energy(h,b,7)[0]
        E,U=eigsh(A,k=1,which='SA',v0=x,tol=2e-7,ncv=16,maxiter=120)
        err=np.linalg.norm(A@U[:,0]-E[0]*U[:,0])
        assert err<1e-5
        if L==3:assert abs(E[0]-ref)<1e-7
        print('L g key dimension E residual<1e-5',L,7,key,n,'%.6f'%E[0],flush=True)
