"""Finite constructive checks. Coordinates doubled except for heights."""
from itertools import combinations, product, permutations
from collections import Counter, defaultdict
from hashlib import sha256
from math import prod

Y=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]
def diff(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def label(v):
    p=tuple(x//2%2 for x in v)
    assert sum(p)%2
    return min(p,tuple(1-x for x in p))
def plan(k,order):
    a,b,c,d=order
    origins={1:[a]*4,2:[a,b,a,b],3:[a,b,c,a],4:[a,b,c,d]}[k]
    origin=dict(zip(order,origins))
    return [diff(y,Y[origin[i]]) for i,y in enumerate(Y)],tuple(sorted(origins))

def covers():
    # Arbitrary signed variables. Keep the sorted multiset of factors, not a numerical sample.
    for k in range(1,5):
        cases=set()
        for p in permutations(range(4)):
            shifts,want=plan(k,p)
            assert all(sum(s)%4==0 for s in shifts)
            hits=[]
            for terms in product(p[:k],repeat=4):
                labels={label(add(shifts[j],Y[i])+(2,)) for j,i in enumerate(terms)}
                if len(labels)==4:hits.append(tuple(sorted(terms)))
            assert set(hits)=={want}
            cases.add(len(hits))
        assert cases==[{1},{4},{6},{24}][k-1]
        print('support',k,'permutations',24,'class covers',cases.pop(),'distinct weight monomials',1)

def test(N,H):
    assert N%2==0 and 0<H[0]<H[1]<H[2]<H[3]<N//2 and all(h%2 for h in H)
    L=2*N
    def wrap(v):return tuple(x%L for x in v)
    def old(v):return sum(v)%4==2 and all(x%2==0 for x in v)
    def delta(v,u):return tuple((a-b+N)%L-N for a,b in zip(v,u))
    def ray(v,j,sgn):return wrap(tuple(x+2*sgn*(i==j) for i,x in enumerate(v)))
    holes=[y+((-2 if i==0 else 2)*H[i],) for i,y in enumerate(Y)]
    graph={}
    for v in product(range(0,L,2),repeat=4):
        if old(v) or v in [(0,0,0,0),(2,2,2,2)]:continue
        sign=1 if v[:3] in Y[1:] else -1
        if v[:3] in Y:
            idx=Y.index(v[:3])
            if 0<(sign*v[3])%L<2*H[idx]:sign=-sign
        graph[v]=[ray(v,i,1-v[i]%4) for i in range(3)]+[ray(v,3,sign)]
    graph[(1,1,1,L-1)]=[(2,0,0,0),(0,2,0,0),(0,0,2,0),(2,2,2,0)]
    assert len(graph)==N**4//2-1
    def facet(c,leaves):
        rays=[delta(v,c) for v in leaves]
        assert all(old(v) for v in leaves) and not old(c)
        assert all(sum(x*x for x in r)==4 for r in rays)
        assert all(sum(x*y for x,y in zip(a,b))==0 for a,b in combinations(rays,2))
        assert len(set(map(label,leaves)))==len(leaves)
    for c,leaves in graph.items():facet(c,leaves)
    deg=Counter(x for vs in graph.values() for x in vs)
    assert len(deg)==N**4//2 and {x for x in deg if deg[x]==3}==set(map(wrap,holes))
    assert set(deg.values())=={3,4}
    # Only centers of marks change across translated cases, never their old tips.
    for k in range(1,5):
        for p in permutations(range(4)):
            shifts,_=plan(k,p)
            ctr=[]
            for j,s in enumerate(shifts):
                c=wrap(add((1,1,1),s)+(holes[j][3]+(-1 if j==0 else 1),))
                assert c not in graph and 0<min(c[3],L-c[3])<N
                facet(c,[wrap(holes[j])])
                ctr.append(c)
            assert len(set(ctr))==4
    for c,t in zip(ctr,holes):graph[c]=[wrap(t)]
    # Complete each odd center with one edge to a single auxiliary tip.
    # Alternate walking directions give the two colors. Verify all degrees after deletion.
    aux=(-1,)*4
    adj=defaultdict(set)
    for c,vs in graph.items():
        for u in vs+([aux] if c in ctr else []):
            adj[c].add(u);adj[u].add(c)
    assert all(len(v)%2==0 for v in adj.values())
    colors=defaultdict(Counter)
    for v in sorted(adj):
        while adj[v]:
            u=v
            while adj[u]:
                w=min(adj[u]);adj[u].remove(w);adj[w].remove(u)
                if aux not in (u,w):
                    lift=int(u in graph)
                    colors[u][lift]+=1;colors[w][lift]+=1
                u=w
            assert u==v
    assert len(colors)==N**4+3
    for v,c in colors.items():
        assert sorted((c[0],c[1]))==([0,1] if v in ctr else [2,2])
    digest=sha256()
    for c,vs in sorted(graph.items()):digest.update(repr((c,vs)).encode())
    print('N',N,'heights',*H,'stars',N**4//2-1,'translated assignments',96,'last graph',digest.hexdigest())
covers()
test(16,(1,3,5,7))
test(20,(3,5,7,9))
test(24,(1,3,7,11))
