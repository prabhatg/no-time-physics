from itertools import combinations
from collections import Counter
from fractions import Fraction as F
def label(n):
    return sum(y for i,y in enumerate((-2,-2,-2,3,3)) if n>>i&1)
modes=[(s,n) for s in range(2) for n in range(32) if n.bit_count()%2==0]
def onsite(sign,N):
    occ={(s,n) for s,n in modes if sign*label(n)>0 or (not n and s<N)}
    cart=sum(sum((1-2*(n>>i&1)) for s,n in occ)**2 for i in range(5))
    flips=4*sum((s,n^(1<<i)^(1<<j)) not in occ for i,j in combinations(range(5),2) for s,n in occ)
    c=F(cart+flips,4)
    return len(occ),c,c+(32 if N!=1 else 16),c+(32 if N!=1 else F(19,4))
print(Counter(label(n) for s,n in modes))
for sign in [1,-1]:
    a=[onsite(sign,n) for n in range(3)]
    print(sign,[(r,*map(str,l)) for r,*l in a])
from flint import arb as A, ctx
ctx.prec=160
def solve(L,gap):
    p=2*A.pi()/L
    k,W=p.sin(),1-p.cos()
    x=gap+2*k
    root=(x*x+4*W*W).sqrt()
    residue=2*W*W/(root*(root+x))
    pole=k+2*W*W/(root+x)
    assert 0<pole<3*k/2 and k-(x+root)/2<0
    return pole,residue
def pr(*xs):
    print(' '.join(v.str(11) if isinstance(v,A) else str(v) for v in xs))
for label,g in [('positive',32),('negative',25),('positive-unshifted',F(83,4)),('negative-unshifted',F(55,4)),('free',0)]:
    gap=A(g.numerator)/g.denominator
    l,r=17,2049
    while r-l>2:
        m=l+2*((r-l)//4)
        if solve(m,gap)[1]>A('1e-6'):l=m
        else:r=m
    assert solve(l,gap)[1]>A('1e-6')>solve(r,gap)[1]
    print(label,'last pass, first fail',l,r)
    for L in sorted({17,31,63,127,255,511,1023,l,r}):pr(L,*solve(L,gap))
print('L, W, detuning threshold, energy quantization half-width for 0.1ppm ambiguity')
for L in [17,31,63,127,255,511,1023]:
    W=1-(2*A.pi()/L).cos()
    eps=A('4.9e-8')
    assert 2*eps+eps**2<A('1e-7')
    pr(L,W,W/1000,W*eps)
