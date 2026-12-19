"""Integer full-cover check versus independent scalar port recursion."""
from flint import fmpz_mat
from fractions import Fraction as Q
from itertools import product,permutations
from math import prod, isqrt, lcm, log
from functools import lru_cache
import numpy as np
bits=list(product((0,1),repeat=3))
def odd(values):
    return prod(v for b,v in zip(bits,values) if sum(b)%2)/prod(v for b,v in zip(bits,values) if sum(b)%2==0)
def ratio(dets): return 1/odd(dets)
def lg(x):
    # use a difference from 1 for small signals
    return float(np.log1p(float(x-1)))

def cover(L,B):
    # Intersect the two total orders, derive undirected covers by reduction.
    arms=[list(range(1+i*(2*L+2),1+(i+1)*(2*L+2))) for i in range(3)]
    n=6*L+8
    second=[0]
    for j in (2,1,0):
        w=arms[j].copy()
        if B[j]:w[L],w[L+1]=w[L+1],w[L]
        second.extend(w)
    second.append(n-1)
    p=np.argsort(second)
    A=np.triu(p[:,None]<p[None,:],1).astype(np.int64)
    H=A@A
    edges=list(zip(*np.nonzero(A*(H==0))))
    assert len(edges)==3*(2*L+3)+sum(B)
    return n,edges,np.bincount(H[A==1],minlength=n).tolist(),arms

@lru_cache(None)
def port(L,b,m):
    # Single arm. No mass at exposed endpoints. C is Dirichlet determinant.
    # Boundary precision [[d,-g],[-g,d]], grow symmetrically with one link at each end.
    w=m*m+2
    C=w*w-(1-b)
    d,g=(Q(1)-w/C,Q(1)/C) if b==0 else (Q(2)-2/w,2/w)
    for j in range(L):
        t=d+1+m*m
        r=t*t-g*g
        C,d,g=C*r,1-t/r,g/r
    return C,d,g
def reduced(L,B,m,s,tw):
    C,d,g=zip(*(port(L,b,m) for b in B))
    u=sum(d)+m*m
    return prod(C)*((u+s)*u-sum(g)**2+tw*sum(g[i]*g[j] for i in range(3) for j in range(i)))
I=((1,0),(0,1)); W=((0,-1),(1,-1)); V=((-1,1),(-1,0))
def full(L,B,m,s,tw,gauge=False,trace=0):
    n,E,H,arms=cover(L,B)
    r=2 if tw or gauge else 1
    phases=[0]*n if not gauge else [(j*j+j+1)%3 for j in range(n)]
    scale=lcm(s.denominator,(m*m).denominator)
    M=fmpz_mat(r*n,r*n)
    def block(i,j,k,v):
        if r==1:M[int(i),int(j)]+=v
        else:
            A=[I,W,V][k%3]
            for a in range(2):
                for b in range(2):
                    M[2*int(i)+a,2*int(j)+b]+=v*A[a][b]
    for i in range(n):block(i,i,0,int(scale*(m*m+(s if i==0 else 0))))
    for i,j in E:
        # transport on the final edge of each arm only
        k=(next(h for h,x in enumerate(arms) if i in x) if j==n-1 and tw else 0)+phases[i]-phases[j]
        block(i,i,0,scale);block(j,j,0,scale)
        block(i,j,k,-scale);block(j,i,-k,-scale)
    if trace:
        assert scale==1
        # Newton sums on rational restriction of scalars
        f=M.charpoly();z=f.degree();T=[]
        for k in range(1,trace+1):
            v=-(k*int(f[z-k]) if k<=z else 0)-sum(int(f[z-j])*T[k-j-1] for j in range(1,min(k,z+1)))
            assert v%r==0
            T.append(v)
        return [v//r for v in T]
    val=int(M.det())
    if r==2:
        root=isqrt(val);assert root**2==val
        val=root
    return Q(val,scale**n)

def evaluate():
    rows=[];checks=0
    for L in [0,1,2,4,8,16,32]:
        h=np.array([cover(L,B)[2] for B in bits])
        assert np.all(h==h[0]+np.array(bits)@(h[[4,2,1]]-h[0]))
        for m in ([Q(0),Q(1,4),Q(1)] if L<=8 else [Q(0)]):
            for s in ([Q(1,16),Q(1),Q(16)] if not m else [Q(1)]):
                for tw in [0,3]:
                    vals=[]
                    for B in bits:
                        p=reduced(L,B,m,s,tw)
                        assert p>0 and p==full(L,B,m,s,tw)
                        if L<=2:assert full(L,B,m,s,tw,True)==p
                        checks+=1
                        vals.append(p)
                    R=ratio(vals)
                    if not m:
                        a=Q(1,2*L+3);b=Q(1,2*L+1)
                        if not tw:assert R==a*(a+2*b)**3/(b*(2*a+b)**3)
                        assert (R>1)==(s*s<tw*tw*a*b)
                    for r in (1,2,3):
                        # Arbitrary single and pair terms, cycle-rank-only exponential.
                        biased=[Q(2)**(2*i-j+3*k+5*i*j-2*j*k+3*k*i)*Q(3,5)**(2+i+j+k)/v**r for (i,j,k),v in zip(bits,vals)]
                        assert odd(biased)==R**r
                    rows.append((L,m,s,tw,R))
    with open('exact.dat','w') as f:
        for L,m,s,tw,R in rows:print(L,m,s,tw,R,'%.13g'%lg(R),file=f)
    print('eight-cell sets',len(rows),'direct determinants',checks)
    for L,m,s,tw,R in rows:
        if s==1 and (not m or L==8):print('L m defect logR',L,m,tw,'%.12g'%lg(R))
    for m in [Q(1,4),Q(1)]:
        find=lambda v:next(r for l,h,s,t,r in rows if l==8 and h==v and s==1 and t==0)
        assert abs(lg(find(m)))<abs(lg(find(0)))
    for L in [0,1,2,4,8]:
        k=6*L+3
        for t in [0,3]:
            a=[full(L,b,Q(0),Q(1),t,trace=k+1) for b in bits]
            delta=[sum((1 if sum(b)%2 else -1)*v for b,v in zip(bits,c)) for c in zip(*a)]
            print('trace L twist firstpower value next',L,t,k,delta[-2],delta[-1])
            assert not any(delta[:-2]) and delta[-2]==4*k
if __name__=='__main__':evaluate()
