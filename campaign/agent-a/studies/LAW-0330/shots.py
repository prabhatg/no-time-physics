"""Direct product of known-mean, disjoint, quadratic readings.
Use exact Weyl correction to the second moment of each local operator.
"""
from field import *
from functools import lru_cache
from itertools import permutations
def budget(f,pts,A,return_mc=False,packet=None):
    if packet is None:
        distances=np.linalg.norm(pts[:,None]-pts[None,:],axis=2)
        assert distances[distances>0].min()>2*(f.radius+1.5 if f.radius else 1)
        C=f.blocks(pts)
    else:C,correction=packet
    G=[[a@c for c in row] for a,row in zip(A,C)]
    @lru_cache(None)
    def cumul(ids):
        i=ids[0];n=len(ids)
        if n==1:return 0.
        total=0.
        for p in permutations(ids[1:]):
            T=G[i][p[0]]
            for j,k in zip(p,p[1:]+(i,)):T=T@G[j][k]
            total+=np.trace(T)
        return 2**(n-1)*total
    @lru_cache(None)
    def centered(ids):
        if not ids:return 1.
        total=0.
        # Enumerate all partitions by choosing the block containing the first element
        for m in range(1,2**(len(ids)-1)):
            group=(ids[0],)+tuple(k for i,k in enumerate(ids[1:]) if m>>i&1)
            rest=tuple(k for i,k in enumerate(ids[1:]) if not (m>>i&1))
            total+=cumul(group)*centered(rest)
        return total
    ids=tuple(range(len(A)))
    def second(S):
        if not S:return 1.
        return centered(tuple(sorted(S*2)))
    signal=centered(ids)
    raw=second(ids)
    corr=[f.corr(a) for a in A] if packet is None else correction
    val=0.
    for m in range(2**len(A)):
        coeff=np.prod([corr[i] for i in ids if m>>i&1])
        val+=coeff*second(tuple(i for i in ids if not (m>>i&1)))
    var=val-signal**2
    if min(corr)>=0:assert val>=np.prod(corr)
    if return_mc:return signal,var,raw-signal**2
    return signal,25*var/signal**2,25*(raw/signal**2-1),np.prod(corr)
def check():
    rng=np.random.default_rng(33001)
    # A classical surrogate, NOT samples from a joint quantum projective experiment
    f=Field(32);pts=shape(2,'eq')
    A=[f.R(0)]*3
    s,v,w=budget(f,pts,A,True)
    cov=np.block(f.blocks(pts))
    M=131072
    X=rng.multivariate_normal(np.zeros(24),cov,M).reshape(M,3,8)
    R=np.einsum('aji,ik,ajk->aj',X,A[0],X)-np.trace(A[0]@f.cov([0,0,0]))
    for sd,variance in [(0,w),(np.sqrt(f.corr(A[0])),v)]:
        z=(R+rng.normal(size=R.shape)*sd).prod(1)
        print('classical added SD, expected and measured mean, SE, predicted and measured var',sd,s,z.mean(),np.sqrt(variance/M),variance,z.var(ddof=1))
        assert abs(z.mean()-s)<5*np.sqrt(variance/M)
        assert abs(z.var()/variance-1)<.15
if __name__=='__main__':
    check()
    rows=[]
    for k in [2,4,8,12,16]:
        for radius in sorted({0,max(0,int(.65*k-1.51))}):
            f=Field(128,radius=radius)
            A=f.R(0)
            pts=shape(k,'eq')
            z=results(f,pts)
            v,N,W,floor=budget(f,pts,[A]*3)
            assert abs(v/z[2]-1)<1e-9
            if radius==0:assert abs(f.corr(A)-(3-9*f.h**2))<1e-10
            g=Field(128,m=.001,radius=radius)
            S,L,C,_=budget(g,pts[:2],[g.R(0),F])
            print('k radius triangle ratio signal N5 classical lower mixed signal N5',k,radius,z[0],v,N,W,25*(floor/v**2-1),S,L)
            rows.append([k,radius,z[0],v,N,W,S,L])
    np.savetxt('shots.dat',rows,fmt='%.14g')
