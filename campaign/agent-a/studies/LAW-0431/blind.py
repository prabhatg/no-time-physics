"""Input at every round is just anonymous parent incidence. A separate audit follows."""
from itertools import combinations
from math import comb
from collections import defaultdict,Counter
import random
rng=random.Random(431001)
def edge(i,j):return (i,j) if i<j else (j,i)
def advance(parents):
    # Local lists, opaque keys. There is no dimension or port number argument.
    offspring=defaultdict(list)
    for i,P in enumerate(parents):
        for g in P:offspring[g].append(i)
    adj=[set() for _ in parents]
    link={}
    for g,offs in offspring.items():
        for i,j in combinations(offs,2):
            assert edge(i,j) not in link
            link[edge(i,j)]=g
            adj[i].add(j);adj[j].add(i)
    new=[(i,) for i,P in enumerate(parents) if len(P)==1]
    # Each edge nominates the entire reverse clique. Deduplicate only at its
    # members using a temporary opaque leader. No membership chosen by its ID.
    nominations=Counter()
    for (i,j),g in link.items():
        S=[i,j]+[k for k in adj[i]&adj[j] if g not in parents[k]]
        S=tuple(sorted(S))
        assert all(edge(a,b) in link for a,b in combinations(S,2))
        nominations[S]+=1
        if (i,j)==S[:2]:new.append(S)
    assert all(v==comb(len(S),2) for S,v in nominations.items())
    assert len(new)==len(set(new))==len(nominations)+sum(len(P)==1 for P in parents)
    rng.shuffle(new)
    return new
def grow(m,N):
    parents=[(0,) for _ in range(m)] # the sole arity input
    layers=[parents]
    for n in range(2,N+1):
        parents=advance(parents)
        layers.append(parents)
    return layers
def audit(m,N,layers):
    # Independently assign an arbitrary root frame, used only AFTER all growth.
    last=[tuple(int(i==j) for j in range(m)) for i in range(m)]
    rng.shuffle(last)
    checked=0
    for n,P in enumerate(layers[1:],2):
        nxt=[]
        out=[set() for _ in last]
        for S in P:
            if len(S)==1:v=tuple(a+int(a>0) for a in last[S[0]])
            else:v=tuple(max(last[j][k] for j in S) for k in range(m))
            assert sum(v)==n and sum(a>0 for a in v)==len(S)
            for j in S:
                delta=tuple(x-y for x,y in zip(v,last[j]))
                assert min(delta)==0 and max(delta)==sum(delta)==1
                out[j].add(delta.index(1));checked+=1
            nxt.append(v)
        assert all(len(O)==m for O in out)
        assert len(set(nxt))==len(P)==comb(n+m-1,m-1)
        last=nxt
    print('blind m',m,'depth',N,'arcs checked after birth',checked,'last',len(last),'unique',len(set(last)))
    return last
for m,N in [(2,30),(3,48),(4,24),(5,12),(6,9)]:
    for _ in range(2):audit(m,N,grow(m,N))
# Eight shuffled tips in a single uncolored graph. Enroll after construction.
L=grow(4,16)
last=audit(4,16,L)
tips=[last.index((j,16-j,0,0)) for j in [1,2,5,6,9,10,13,14]]
p=L[-1]
S=advance(p)
enrolled={frozenset(tips[j:j+2]) for j in range(0,8,2)}
got={frozenset(s) for s in S if len(s)==2 and set(s)<=set(tips)}
assert got==enrolled
# exhaustive permutations of tip order. A blind guess pairs consecutive entries.
from itertools import permutations
hit=0
for perm in permutations(tips):
    guess={frozenset(perm[j:j+2]) for j in range(0,8,2)}
    hit+=guess==enrolled
print('enrolled blind fixed guess',hit,'of 40320, incidence exact',got==enrolled)
assert hit==384
