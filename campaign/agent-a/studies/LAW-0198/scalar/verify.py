"""Independent exact checker. Integer Hamiltonians with entries in 10^-7 units."""
import csv
import numpy as np
from itertools import product
from functools import lru_cache
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

unit=10**7
def enumerate_ring(q,sea):
    return [s for s in product(range(-(sea!=0),2),repeat=4) if sum(s)==q]
@lru_cache(None)
def graph(a,b,sea,twist=False):
    # Rings in bit/mixed radix order. Site values (nA,nB,Z).
    states=[tuple(zip(x,y,z)) for z in product((1,-1),repeat=4)
            for y in enumerate_ring(b,sea) for x in enumerate_ring(a,sea)]
    ids={x:i for i,x in enumerate(states)}
    row=[];col=[];val=[];f=[];g=[];j=[]
    for r,s in enumerate(states):
        dens=0;scalar=0;grad=0
        for k,(x,y,z) in enumerate(s):
            dens+=abs(x)+abs(y)
            scalar-=(abs(x)+abs(y))*z
            l=(k+1)%4
            u,v,w=s[l]
            grad-=z*w
            t=list(s)
            t[k]=(x,y,-z)
            row.append(r);col.append(ids[tuple(t)]);val.append(-unit)
            for p,q in ((1,0),(0,1)):
                t[k]=(x+p,y+q,z);t[l]=(u-p,v-q,w)
                m=ids.get(tuple(t))
                if m is not None:
                    row.extend((m,r));col.extend((r,m));val.extend([(1 if twist and k==3 else -1)*5*(unit//8)]*2)
        f.append(dens);g.append(scalar);j.append(grad)
    hop=coo_matrix((val,(row,col)),shape=(len(ids),)*2).tocsr()
    assert (hop!=hop.T).nnz==0 and max(abs(hop).sum(1).A1)<=14*unit
    if twist:
        def perm(rule):
            return coo_matrix(([g for m,g in rule],([m for m,g in rule],np.arange(len(ids)))),shape=hop.shape).tocsr()
        T=perm([(ids[s[3:]+s[:3]],(-1 if (s[3][0]+s[3][1])%2 else 1)) for s in states])
        R=perm([(ids[s[::-1]],1) for s in states])
        return hop,np.array(f),np.array(g),np.array(j),T,R
    pairs={}
    for i,s in enumerate(states):
        reflection=s[::-1]
        tr2=s[2:]+s[:2]
        tr2r=tr2[::-1]
        fst=tuple(sorted(set([i,ids[reflection]])))
        snd=tuple(sorted(set([ids[tr2],ids[tr2r]])))
        if fst<snd:
            pairs[fst]=snd
    I=[];J=[];V=[]
    for l,(plus,minus) in enumerate(sorted(pairs.items())):
        for side,sign in ((plus,1),(minus,-1)):
            for i in side:
                I.append(i);J.append(l);V.append(sign)
    Q=coo_matrix((V,(I,J)),shape=(len(ids),len(pairs)),dtype=np.int64).tocsr()
    return hop,np.array(f),np.array(g),np.array(j),Q

def sector(a,b,sea,h,d,t):
    hop,f,g,j,Q=graph(a,b,sea)
    hop=hop.copy()
    hop.data[hop.data==-5*(unit//8)]=-t
    D=f*d+g*(unit//2)*h+j*(unit//8)
    assert min(D)>-unit and max(D)<60*unit
    H=hop+diags(D,dtype=np.int64)
    return H,Q

def minimum(H,ref):
    assert np.max(abs(H).sum(1).A1)<74*unit
    if H.shape[0]>1:
        _,v=eigsh(H*1.,k=1,which='SA',v0=np.ones(H.shape[0]),tol=1e-13)
        v=abs(v.ravel())
    else:v=np.ones(1)
    # refine positive amplitudes by shift iteration
    v=v/max(v)
    for i in range(30):
        v=75*v-H@v/unit
        v/=max(v)
    a=np.rint(v*10**15).astype(np.int64)
    assert min(a)>0 and max(a)<=10**15
    # split to keep each sparse product in int64
    p=H@(a//10**8);q=H@(a%10**8)
    y=[int(l)*10**8+int(r) for l,r in zip(p,q)]
    lo=min(t//int(x) for t,x in zip(y,a))
    hi=max(-(-t//int(x)) for t,x in zip(y,a))
    if ref is not None:
        assert ref-5<=lo<=hi<=ref+5,(ref,lo,hi)
    return lo

def inertia(H,Q,ref,upper=True,project=None):
    W=(Q.T@Q).diagonal()
    assert min(W)>=1 and max(W)<=4
    M=Q.T@H@Q
    n=len(W)
    assert np.max(abs(M).sum(1).A1)<300*unit and n<=2500
    assert abs(ref)<20*unit
    X=M-diags(W*ref,dtype=np.int64)
    # upper by exact Rayleigh sign, sums accumulated as Python integers
    u=eigsh(X*1.,k=1,which='SA',v0=np.random.default_rng(198).normal(size=n),tol=1e-12)[1].ravel()
    a=np.rint(u*10**8).astype(np.int64)
    assert np.max(abs(a))<=10**8 and np.any(a!=0)
    if upper:
        assert sum(int(x)*int(y) for x,y in zip(a,(X@a)-5*W*a))<0
        if project is not None:project(Q@a,ref)
    # lower by exact residual enclosure of a dyadic factor.
    X=X.toarray()
    Y=X.copy()
    Y[np.diag_indices(n)]+=3*W
    R=np.linalg.cholesky(Y/unit)
    del X
    D=2**19
    assert np.max(abs(R))<32
    q=np.rint(R*D**2).astype(np.int64)
    h,l=q//D,q%D
    del R,q
    def mul(x,y):
        # dot products and all subsums fit exactly in the binary64 significand
        for z in (x,y):
            assert np.max(np.sum(z*z,axis=1))<2**52
        return (x.astype(float)@y.astype(float).T).astype(np.int64)
    xx=mul(h,h);xy=mul(h,l);yy=mul(l,l)
    # floor Y D²/unit by quotient + positive residue
    U=(Y//unit)*D**2+((Y%unit)*D**2)//unit
    del Y,h,l
    residue=U-xx-(xy+xy.T)//D-yy//D**2
    # floor uncertainty <3 per entry, symmetric row norm
    assert np.max(abs(residue))<10**10
    assert int(np.max(np.sum(abs(residue)+3,axis=1)))*unit < 2*D**2
    return n

if __name__=='__main__':
    print('sea h2 t Delta V C E V1 C1 E1 maxDim1')
    for line in list(csv.reader(open('targets.csv')))[1:]:
        sea,h,t,d,*targets=map(int,line)
        assert sea in (0,1) and h in (0,1,2) and unit<=d<=6*unit
        assert 0<t<=unit and len(targets)==6 and all(abs(x)<20*unit for x in targets)
        dims=[]
        for a in range(5):
            for b in range(a+1):
                H,Q=sector(a,b,sea,h,d,t)
                lo=minimum(H,targets[a+b] if a<=1 else None)
                if a+b: assert lo>targets[0]+5
                if a<=1:
                    dims.append(inertia(H,Q,targets[3+a+b]))
        print(sea,h,t,d,*targets,max(dims))
