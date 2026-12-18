"""Exact monomial orbits and polynomial identities. No tolerance or sampled direction."""
from itertools import combinations_with_replacement as cr, permutations,product
from collections import Counter,defaultdict
from functools import lru_cache
from sympy import Matrix,zeros
def dims(d,n):
    I=range(d)
    pairs=list(cr(I,2))
    full=[(a,b,q) for a,b in cr(pairs,2) for q in cr(I,n)]
    def act(p,a):return tuple(sorted(p[i] for i in a))
    def perm(p,a,b,q):return (*sorted([act(p,a),act(p,b)]),act(p,q))
    index={}
    m=0
    for a,b,q in full:
        if (a,b,q) in index or any(v%2 for v in Counter(a+b+q).values()):continue
        for p in permutations(I):index[perm(p,a,b,q)]=m
        m+=1
    def matrix(rows):
        return Matrix([list(r) for r in sorted(set(map(tuple,rows))) if any(r)]) if rows else zeros(0,m)
    rows=defaultdict(lambda:[0]*m)
    tt=[[0]*m for _ in range(2)]
    for (a,b,q),col in index.items():
        for h,g in [(a,b),(b,a)]:
            for j in [0,1]:
                rows[h,g[j],tuple(sorted(q+(g[1-j],)))][col]+=1
        if q==(d-1,)*n:
            for k,values in enumerate([{(0,0):1,(1,1):-1},{(0,1):1}]):
                tt[k][col]+=values.get(a,0)*values.get(b,0)
    G=matrix(rows.values())
    F=zeros(0,m)
    if d==4:
        # Reflection in (1,1,1,1)/2. Use 2R so all coefficients are integers.
        R=[[2*int(i==j)-1 for j in I] for i in I]
        @lru_cache(None)
        def transform(a,b):
            v=Counter()
            for i,j,k,l in product(I,repeat=4):
                key=tuple(sorted([tuple(sorted([i,j])),tuple(sorted([k,l]))]))
                v[key]+=R[a[0]][i]*R[a[1]][j]*R[b[0]][k]*R[b[1]][l]
            return [(k,u) for k,u in v.items() if u]
        @lru_cache(None)
        def momentum(q):
            v=Counter()
            for x in product(I,repeat=n):
                t=1
                for i,j in zip(q,x):t*=R[i][j]
                v[tuple(sorted(x))]+=t
            return [(k,u) for k,u in v.items() if u]
        Z=defaultdict(lambda:[0]*m)
        for (a,b,q),col in index.items():
            Z[a,b,q][col]-=2**(4+n)
            for (i,j),u in transform(a,b):
                for l,t in momentum(q):Z[i,j,l][col]+=u*t
        F=matrix(Z.values())
    # Einstein polynomial q²(tr h²−tr² h) −2|hq|² +2 tr(h) q·h·q
    if n==2:
        E=Counter()
        def add(a,b,q,w):
            E[(*sorted([tuple(sorted(a)),tuple(sorted(b))]),tuple(sorted(q)))]+=w
        for i,j,k in product(I,repeat=3):
            add((i,j),(i,j),(k,k),1)
            add((i,i),(j,j),(k,k),-1)
            add((i,j),(i,k),(j,k),-2)
            add((i,i),(j,k),(j,k),2)
        e=Matrix([next(E[key] for key,v in index.items() if v==i) for i in range(m)])
        assert all(E[key]==(e[index[key]] if key in index else 0) for key in full)
        assert G*e==zeros(G.rows,1) and F*e==zeros(F.rows,1)
        assert Matrix(tt)*e==Matrix([2,2])
    for name,A in [('B'+str(d),zeros(0,m))]+([('F4',F)] if d==4 else []):
        L=A.col_join(G)
        N=L.nullspace()
        assert all(L*v==zeros(L.rows,1) for v in N)
        T=Matrix(tt)*Matrix.hstack(*N) if N else zeros(2,0)
        print(name,n,'ambient',len(full),'invariants',m-A.rank(),'gauge',len(N),
              'TT rank',T.rank(),'split',T.row(0)!=T.row(1))
        if n==0:assert not N
        if n==2:assert len(N)==1 and m-A.rank()==(5 if name=='F4' else 9)
        if n==4 and T.rank()==2:
            # Geometric normalization: action P=0 C=2 along last axis.
            sol,params=T.gauss_jordan_solve(Matrix([0,2]))
            v=Matrix.hstack(*N)*sol.subs({x:0 for x in params})
            assert L*v==zeros(L.rows,1) and Matrix(tt)*v==Matrix([0,2])
            print(name,'witness',list(v))
            print('orbits',*[key for key in index if key==min(k for k in index if index[k]==index[key])])
for d in [3,4]:
    for n in [0,2,4]:dims(d,n)
