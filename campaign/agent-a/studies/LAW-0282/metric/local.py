"""Exact quadratic-order rooted motif contributions in unit-mass normalization."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

ANGULAR={0:Fraction(1),2:Fraction(1,1200),4:Fraction(1,307200)}
RAY=(1,8,192,9216)  # 4^k k! (k+1)!, k=0 through 3

def edge(e):
    i,j=e
    assert i!=j
    return (i,j) if i<j else (j,i)

def power(s,B):
    return Counter([(0,j) for j in range(1,s+1)]+[edge(e) for e in B])

def graph_coeff(counts):
    """One partition per chiral split, vertices encoded by 2*label+chirality."""
    terms=[]
    for (i,j),k in counts.items():
        terms.append([[(u,v,a) for u,v,a in ((2*i,2*j+1,r),(2*j,2*i+1,k-r)) if a]
                      for r in range(max(0,k-2),min(2,k)+1)])
    total=0
    for split in product(*terms):
        adj=defaultdict(list)
        for unit in split:
            for u,v,a in unit:
                adj[u].extend([v]*a)
                adj[v].extend([u]*a)
        if any(len(lst)>2 for lst in adj.values()):continue
        seen=set()
        w=1
        for root in adj:
            if root in seen:continue
            stack=[root]
            path=False
            n=0
            while stack:
                i=stack.pop()
                if i in seen:continue
                seen.add(i)
                n+=1
                if len(adj[i])==1:path=True
                stack.extend(adj[i])
            if path:w*=2
            elif n>2:w*=3
        total+=w
    return total

@lru_cache(None)
def moment(s,B=()):
    counts=power(s,B)
    p=ANGULAR[s]*graph_coeff(counts)
    for k in counts.values():p*=RAY[k]
    return p

def mu(s,e):
    return moment(s,(edge(e),))-32*moment(s)

def bare(e,f):
    e,f=edge(e),edge(f)
    return 128 if e==f else (-256 if set(e)&set(f) else 0)

@lru_cache(None)
def delta(s,e,f):
    """Coefficient of connected <Q_e Q_f> per doubled rooted s-spoke motif."""
    e,f=edge(e),edge(f)
    return (moment(s,(e,f))-32*(moment(s,(e,))+moment(s,(f,)))+
            moment(s)*(1024-bare(e,f)))
