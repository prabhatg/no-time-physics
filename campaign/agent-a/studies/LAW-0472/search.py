from causal import *
from itertools import combinations
from scipy.sparse import lil_matrix
from functools import lru_cache
D=range(4)
S=range(3)
pairs=list(product(U,repeat=2))
def k(i,a,b):return 16*i+4*a+b
def q(u,a):return 1024+4*U.index(u)+a
def mask(m):return [i+1 for i in S if m[i]]
def chi(u,m):return (-1)**sum(a*b for a,b in zip(u,m))
def rows(kind='local',own=False):
    for u in U:
        yield {q(u,a):1 for a in D},1
        if not own:
            for i in S:
                if u[i]==0:
                    t=list(u);t[i]=1
                    yield {q(u,i+1):1,q(tuple(t),i+1):-1},0
    for a in (1,2,3):
        yield {q(u,a):1 for u in U},2
        for m in U:
            if sum(m)>=2 and m[a-1]:
                yield {q(u,a):chi(u,m) for u in U},0
    for i in range(64):
        yield {k(i,a,b):1 for a,b in product(D,repeat=2)},1
    # Symmetry between slots is without loss. Fix one marginal.
    for i,(u,t) in enumerate(pairs):
        for a,b in product(D,repeat=2):
            j=k(i,a,b);l=k((i%8)*8+i//8,b,a)
            if j<l:yield {j:1,l:-1},0
    for u in U:
        for m in U:
            if sum(m)==1 and kind!='strong':continue
            for a in D:
                flags=[0]+(mask(m) if kind in ('term','prior') else [])
                for b in flags:
                    row={k(i,a,j):chi(t,m) for i,(v,t) in enumerate(pairs) if v==u for j in D if b==0 or j==b}
                    if not sum(m):row[q(u,a)]=-8
                    yield row,0
    for m,n in pairs[1:]:
        active=list(set(mask(m)+mask(n)))
        if kind!='prior' and len(active)<3 and (sum(m)%2 or sum(n)%2):continue
        for a,b in product([0]+active,repeat=2):
            if a==b==0:continue
            yield {k(i,p,r):chi(x,m)*chi(y,n) for i,(x,y) in enumerate(pairs)
                   for p,r in product(D,repeat=2) if (a==0 or p==a) and (b==0 or r==b)},0
@lru_cache(None)
def problem(kind,own):
    table=list(rows(kind,own))
    A=lil_matrix((len(table),1056),dtype=int)
    for j,(r,_) in enumerate(table):
        for i,t in r.items():A[j,i]=t
    return A.tocsr(),np.array([b for _,b in table])
def score():
    d=np.zeros((8,4),int)
    for i,u in enumerate(U):
        if sum(u)==1:d[i,label(u)]=1
    return d
def solve(kind,own,d):
    A,b=problem(kind,own)
    r=linprog(np.r_[np.zeros(1024),-d.ravel()],A_eq=A,b_eq=b,method='highs-ipm' if kind=='prior' else 'highs')
    assert r.success
    return r
