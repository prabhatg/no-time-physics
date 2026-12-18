"""Local Wilson slab with the Zeng et al. bond transfer. One BLAS thread."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from itertools import product
from collections import defaultdict
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
q=np.array([3,4,5,0])
r=np.array([4,-3,0,-5])
ell=np.array([[1,-2,1,2],[2,1,-2,1]])
v=np.array([-1,-1,1,1])
assert not (q*v@q or np.any(ell@q) or np.any(ell@r) or np.any(ell@(v[:,None]*ell.T)))
def sectors(L):
    m=2*L-1
    D=defaultdict(list)
    for n in product(range(m+1),repeat=4):
        D[(q@n-6*m,r@n+2*m)].append(n)
    return D
def states(L,counts):
    m=2*L-1
    y=np.arange(2**m,dtype=np.int32)
    t=np.bitwise_count(y)
    by=[y[t==j] for j in range(m+1)]
    def span(n):
        x=np.array([0],dtype=np.int32)
        for j in n[::-1]:
            x=((x[:,None]<<m)+by[j]).ravel()
        return x
    return np.sort(np.concatenate([span(n) for n in counts]))
def generators(L):
    m=2*L-1
    for i in range(4):
        for j in range(L):
            b=i*m+j
            # B dispersion -v sin k
            yield 0,0.5j*v[i],(b+1,-(i*m+(j+1)%L+1))
            for p in range(1,L):
                k=2*np.pi*p/L
                w=(1-np.cos(k))*np.exp(1j*j*k)/np.sqrt(L)
                yield 0,w,(b+1,-(i*m+L+p))
    for j in range(L):
        for row in ell:
            ops=[]
            for i,c in enumerate(row):
                ops.extend([-int(np.sign(c))*(i*m+(j+h)%L+1) for h in range(abs(c))])
            yield 1,1,tuple(ops)

def build(L,x):
    m=2*L-1
    N=len(x)
    diag=np.zeros(N)
    for i in range(4):
        for p in range(1,L):
            diag+=v[i]*np.sin(2*np.pi*p/L)*((x>>(i*m+L+p-1))&1)
    groups=[[[],[],[]] for _ in range(2)]
    for g,w,ops in generators(L):
        mask=req=phase=0; sign=1
        for t in ops[::-1]:
            z=1<<(abs(t)-1)
            assert not mask&z
            if (mask&(z-1)).bit_count()%2:sign=-sign
            phase^=z-1
            mask|=z
            if t<0:req|=z
        col=np.where((x&mask)==req)[0].astype(np.int32)
        ket=x[col]
        row=np.searchsorted(x,ket^mask).astype(np.int32)
        assert np.array_equal(x[row],ket^mask)
        val=sign*w*(1-2*(np.bitwise_count(ket&phase).astype(np.int8)%2))
        for a,b in zip(groups[g],(row,col,val)):a.append(b)
    def mat(t):
        i,j,d=[np.concatenate(z) for z in t]
        a=coo_matrix((d,(i,j)),shape=(N,N)).tocsr()
        return a+a.conj().T
    return mat(groups[0])+diags(diag),mat(groups[1])

def energy(A,B,g):
    n=A.shape[0]
    H=A+g*B
    if n<64:
        h=np.linalg.eigvalsh(H.toarray())
        return h[:2] if n>1 else [h[0],np.inf]
    vals,U=eigsh(H,k=2,which='SA',tol=1e-9,v0=np.random.default_rng(200+n).standard_normal(n),ncv=23)
    assert np.max(np.linalg.norm(H@U-U*vals,axis=0))<1e-6
    return sorted(vals)

if __name__=='__main__':
    for L in [2,3]:
        data=[]
        for key,counts in sectors(L).items():
            a,b=build(L,states(L,counts))
            for g in (5,7):
                for u in energy(a,b,g):
                    data.append((u,key,g))
        for g in (5,7):
            top=sorted(z for z in data if z[2]==g)[:5]
            orbit=sorted(tuple(map(int,k)) for _,k,_ in top[:4])
            assert orbit==[(-2,-1),(-1,2),(1,-2),(2,1)]
            assert top[3][0]-top[0][0]<1e-7
            print("L g dim",L,g,2**(8*L-4),"orbit",orbit, "E0 gap Lgap above4",*(format(w,".7f") for w in (top[0][0],top[1][0]-top[0][0],L*(top[1][0]-top[0][0]),top[4][0]-top[0][0])),flush=True)
