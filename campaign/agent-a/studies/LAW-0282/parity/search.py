from itertools import permutations,combinations
from collections import Counter,defaultdict
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
O=(0,0,0,0)
e=[tuple(int(i==j) for i in range(4)) for j in range(4)]
def E(i,j):return tuple(sorted((i,j)))
def Q(i,a,b):return frozenset(E(i,add(i,e[d])) for d in (a,b))
def action(simplex):
    for i in sorted(simplex):
        others=sorted(simplex-{i})
        base=frozenset(E(i,j) for j in others)
        yield (base,base)
        for j,k in combinations(others,2):
            yield (base|{E(j,k)},base-{E(i,j),E(i,k)})
def cells(x):
    for perm in permutations(e):
        pts=[O]
        for v in perm:pts.append(add(pts[-1],v))
        for i in pts:yield frozenset(add(x,sub(p,i)) for p in pts)
def table(q):
    cloud=set(s for ed in q for s in cells(ed[0]) if ed[1] in s)
    return {a:b for s in sorted(cloud,key=lambda c:sorted(c)) for a,b in action(s)}
def compatible(qs,fs):
    counts=Counter(v for pair in qs+fs for edge in pair for v in edge)
    return all(d%2==0 and d<=8 for d in counts.values()),counts
def find(qs):
    target=frozenset()
    for q in qs: target=target^q
    T=table(target)
    # second term also must hit a target edge if the two have equal length
    assert target not in T
    seen=set()
    for a,fa in T.items():
        b=a^target
        if b not in T or b in seen:continue
        seen.add(a)
        ok,d=compatible(qs,[fa,T[b]])
        if not ok: continue
        yield a,fa,b,T[b]
from functools import lru_cache
@lru_cache(None)
def edge_table(ed):
    return {a:b for s in cells(ed[0]) if ed[1] in s for a,b in action(s) if ed in a}
def byedge(q):
    out={}
    for ed in sorted(q):out.update(edge_table(ed))
    return out
def find3(qs):
    target=qs[0]^qs[1]
    seen=set()
    for a,fa in byedge(target).items():
        r=target^a
        assert len(r)>1
        if len(r)>10:continue
        T=byedge(r)
        for b,fb in T.items():
            c=r^b
            if c not in T:continue
            key=frozenset([a,b,c])
            if key in seen:continue
            seen.add(key)
            ok,d=compatible(qs,[fa,fb,T[c]])
            if ok:yield a,fa,b,fb,c,T[c],d
