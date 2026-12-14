"""Koszul and Z2 audit for CICY 6732. Inputs from arXiv:1202.1757, Figs. 1, 2."""
from itertools import combinations
from math import prod
from collections import Counter

# Socle coordinates. The Z2 eigenvalues come in equal minus and plus blocks.
dims = (1,1,1,1,5)
Q = ((1,0,0,0,1),)*2 + ((0,1,0,0,1),)*2 + ((0,0,1,2,1),(0,0,1,0,1))
signs = (-1,1,-1,1,-1,1)
zero = (0,)*5
L3,L4,L5 = (0,0,-2,1,0),(0,-2,1,-1,1),(-2,0,1,-1,1)
def plus(*vs): return tuple(map(sum,zip(*vs)))
def neg(v): return tuple(-x for x in v)

def powers(n,d):
    if n==1:
        yield (d,)
    else:
        for j in range(d+1):
            for tail in powers(n-1,d-j):
                yield (j,)+tail

def tensor(A,B):
    return Counter({s:sum(m*B[s*t] for t,m in A.items()) for s in (1,-1)})

def ambient(L,twist):
    # Laurent basis, including top forms with exponents -1-b_i.
    p,R=0,Counter([twist])
    for n,w in zip(dims,L):
        if -n<=w<0: return None
        if w<0: p+=n
        d=w if w>=0 else -w-n-1
        R=tensor(R,Counter((-1)**(sum(a[:(n+1)//2])+((n+1)//2 if w<0 else 0))
                           for a in powers(n+1,d)))
    return p,(R[1],R[-1])

def page(L,twist=1,qs=Q):
    rows={}
    for size in range(7):
        for J in combinations(range(6),size):
            v=plus(L,*(neg(qs[j]) for j in J))
            out=ambient(v,twist*prod(signs[j] for j in J))
            if out:
                p,R=out
                rows[tuple(j+1 for j in J)]=(p-size,R)
    return rows

# Restrictions used in Euler sequence.
assert page(zero)=={():(0,(1,0)), (1,2,3,4,5,6):(3,(1,0))}
for i,n in enumerate(dims):
    t=tuple(int(i==j) for j in range(5))
    assert page(t)=={():(0,((n+1)//2,)*2)}
aut=sum((n+1)**2-1 for n in dims)
autZ=sum((n+1)**2//2-1 for n in dims)
assert (aut,autZ)==(47,21)
# Independent polynomials of equal degree, Q5 not divisible by Q6.
normal=[]; invariant=[]
for i,q in enumerate(Q):
    terms=page(q,signs[i])
    assert all((J==() and t==0) or (len(J)==1 and t==-1) or
               (i==5 and J==(5,) and (t,R)==(0,(1,0)))
               for J,(t,R) in terms.items())
    normal.append(sum((-1 if t else 1)*sum(R) for t,R in terms.values()))
    invariant.append(sum((-1 if t else 1)*R[0] for t,R in terms.values()))
assert normal==[10,10,10,10,32,12] and invariant==[5,5,5,5,16,6]
assert (sum(normal)-aut,sum(invariant)-autZ)==(37,21)
print('VERIFIED normal dimensions',normal,invariant)
print('VERIFIED all / invariant shape counts',37,21,'polynomial',36,20)
assert ambient(plus(Q[5],neg(Q[4])),signs[4]*signs[5])==(1,(1,0))
print('VERIFIED extra Q6 section from Q5, invariant')
# H^1 on each off-diagonal restricted block is entirely ambient.
for a,b in [(L4,L5),(L5,L4)]:
    P=page(plus(a,neg(b)))
    assert P=={():(1,(1,2)),(1,2,3,4,5,6):(2,(1,2))}
# Nontrivial extension after factoring out O(c+E) is the Euler sequence on d.
new=Q[:4]+((0,0,1,1,1),)*2
for a in [L4,L5]:
    H=plus(L3,a)
    assert page(H)=={(6,):(1,(1,0)),(5,):(2,(1,0))}
    assert not page(H,qs=new)
    print('VERIFIED',H,'split',page(H),'moved',page(H,qs=new))
# On the d-line cup 1 with the extension represented by 1/(d0*d1).
assert ambient((0,0,0,-2,0),1)==(1,(0,1))
assert ambient((0,0,0,-1,0),1) is None
print('VERIFIED odd Laurent generator, opposite polynomial signs, nonzero connecting map')
