"""Probe arbitrary extra finite Abelian singlet charges on all-granted arrows."""
from residual import *
from functools import cache
from sympy.matrices.normalforms import hermite_normal_form
from sympy import Matrix, zeros

V='12345'
Z=(0,)*5
def excess(a,b=V):
    assert len(a)==len(b)
    return tuple(a.count(i)-b.count(i) for i in V)
def relation(seq):
    return tuple(sorted(set(seq)-{Z}))
@cache
def hnf(seq):
    m=Matrix(seq).T if seq else zeros(5,0)
    return hermite_normal_form(m)
def possible(rel,avoid):
    h=hnf(rel)
    return all(hnf(relation(rel+(a,)))!=h for a in avoid)
def partitions(p=()):
    if len(p)==5: yield p
    else:
        for i in range(max(p,default=-1)+2): yield from partitions(p+(i,))

data=[]
for T,F,H,A,rows in cases:
    if len(H)>1:continue
    h,=H
    assert all(len(ancestors(i,A))==5 for i in V)
    U={relation(excess(T[i]+T[p[i]],h) for i in I) for p in P}
    D={relation(excess(T[i]+F[p[i]]+h) for i in I) for p in P}
    both={relation(u+d) for u,d in product(U,D)}
    B=relation(excess(f,h) for f in F)
    R=relation(excess(t+f+g) for t in T for f,g in combinations(F,2))
    assert not any(Z==excess(f,h) for f in F)
    assert not any(Z==excess(t+f+g) for t in T for f,g in combinations(F,2))
    lo=[len(A)+1]*2
    for p in partitions():
        m=sum(p[int(a)-1]!=p[int(b)-1] for a,b in A)
        if m>=max(lo):continue
        eq=relation(excess(a,b) for a,b in combinations(V,2) if p[int(a)-1]==p[int(b)-1])
        for i,avoid in enumerate((B,relation(B+R))):
            if m<lo[i] and any(possible(relation(r+eq),avoid) for r in both):lo[i]=m
    def evaluate(t,r,n):
        return sum(x*y for x,y in zip(t,r))%n
    def witness(cost,avoid):
        if cost>len(A):return None
        for n in range(2,13):
            for t in product(range(n),repeat=4):
                if sum(evaluate(t,excess(a,b),n)!=0 for a,b in A)!=cost:continue
                if all(evaluate(t,v,n) for v in avoid) and any(all(evaluate(t,v,n)==0 for v in r) for r in both):
                    return n,t+(0,),[(a+b,evaluate(t,excess(a,b),n)) for a,b in A if evaluate(t,excess(a,b),n)]
        raise AssertionError((rows[0],cost))
    w=witness(lo[0],B)
    assert w==witness(lo[1],relation(B+R)) and lo[0]==lo[1]
    assert (lo==[3,3]) if rows[0]=='243' else (lo==[len(A)+1]*2)
    print('row',rows[0],'copies',len(rows),'min',lo[0] if w else 'impossible','witness',w)
    data.append((rows,A,both,B,R,w))
