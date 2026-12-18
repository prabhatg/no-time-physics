from orders import *
from fractions import Fraction as F
from math import lcm
from sympy import Matrix
def add(vs):return list(map(sum,zip(*vs)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def analyze(n,kind):
    N=comb(n,2); d=2 if kind=='plane' else N+1
    scale=lcm(*range(1,2*N+2)) if kind=='real' else 4**N
    def dual(v):
        if kind!='real':return v
        return [sum((scale//(i+j+1))*v[j] for j in range(d)) for i in range(d)]
    def ip(v,w):return dot(v,dual(w))
    def weights(r):return vec(r,kind,N)
    m=multiplicity[n];V=[weights(r) for r in m]
    assert all(ip(v,v)>0 for v in V)
    W=[[x*m[r] for x in weights(r)] for r in m]
    full=add(W)
    assert full==weights(()) and ip(full,full)==scale
    if n:
        # Sum individual labelled continuations of every history, equivalently grouped
        # by final class. Also verify every class pair's inner product after restriction.
        cols={}
        for P in hist[n-1]:
            summed=add([weights(u) for u in children(P)])
            assert summed==weights(P)
            col=Counter(canon[n][c] for c in children(P))
            root=canon[n-1][P]
            assert cols.setdefault(root,col)==col
        for p,q in combinations(cols,2):
            a,b=[add([[count*x for x in weights(c)] for c,count in cols[w].items()]) for w in [p,q]]
            assert ip(a,b)==ip(weights(p),weights(q))
    rank=Matrix(V).rank()
    if kind=='plane' and n>=2:assert rank==2
    good=0;proper=0
    for p,v in zip(m,W):
        mass=F(ip(v,v),scale);cross=F(ip(v,full),scale)-mass
        if cross==0:
            good+=1;proper+=int(0<mass<1)
        if n in [3,5] and p==canon[n][triple if n==3 else lab]:
            print('event',kind,n,p,m[p],marks(p),'weight cross complement',mass,cross,1-mass-2*cross)
        print('class',kind,n,','.join(map(str,p)) or '-',m[p],*marks(p),mass,cross)
    print('summary',kind,n,len(hist[n]),len(m),'rank',rank,'singletons',good,proper)
    if n<2 or n>4:return
    # Enumerate one member of each complementary pair. Exclude class 0 and empty event.
    cnt=ok=0;dist=Counter();v=[0]*d
    for mask in range(1,1<<(len(W)-1)):
        j=(mask&-mask).bit_length()
        h=mask^(mask>>1)
        sign=1 if h>>(j-1)&1 else -1
        v=[a+sign*b for a,b in zip(v,W[j])]
        x=dual(v);w=dot(x,v)
        if dot(x,full)==w:
            cnt+=1
            if 0<w<scale:ok+=1;dist[F(w,scale)]+=1
    print('partitions',kind,n,'decoherent proper',cnt,ok,sorted(dist.items())[:10])
for n in range(7):
    for kind in ('plane','circle','real'):analyze(n,kind)
# Fit one scalar weight to just the lab, preserve total normalization.
lam=F(1024,1151)
assert lam*F(127,128**2)-(1-lam)*F(1,16)==0
print('fitted real component, lab mass, triple interference',lam,
      lam*F(1,128**2)+(1-lam)*F(1,16),lam*F(3,8)*F(5,8)-(1-lam)*F(3,8))
# Cross terms from the two prefixes of the same triple.
parts=Counter()
for r in hist[3]:
    if canon[3][r]==canon[3][triple]:parts[bool(r[1])]+=1
assert parts[True]==1 and parts[False]==2
print('triple refinement overlap',F(parts[False]*parts[True],8))
