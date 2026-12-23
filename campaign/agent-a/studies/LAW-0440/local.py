"""Grow port tables via squares. No displacement addresses or word reduction."""
from random import Random
from math import comb
def build(d,R,seed):
    ports=[i for i in range(-d,d+1) if i]
    rng=Random(seed)
    adj=[{}]
    prev=[]
    shell=[0]
    for r in range(1,R+1):
        rng.shuffle(shell)
        pairs={(i,p):{(i,p)} for i in shell for p in ports if p not in adj[i]}
        for a in prev:
            children=[(p,b) for p,b in adj[a].items() if b in active]
            for p,b in children:
                for q,c in children:
                    if p!=q and p!=-q:
                        pairs[b,q].add((c,p))
        new=[]
        for proposal,clique in pairs.items():
            assert all(pairs[k]==clique for k in clique)
            if proposal!=min(clique,key=lambda k:k[1]):continue
            site=len(adj)
            adj.append({})
            new.append(site)
            for i,p in clique:
                assert p not in adj[i] and -p not in adj[site]
                adj[i][p]=site
                adj[site][-p]=i
        assert len(adj)==sum(2**j*comb(d,j)*comb(r,j) for j in range(d+1))
        assert all(len(adj[i])==2*d for i in shell)
        prev,shell=shell,new
        active=set(new)
    assert all(adj[j][-p]==i for i,row in enumerate(adj) for p,j in row.items())
    # Independent test of path statistics on the completed graph
    u={0:1}
    from fractions import Fraction
    S=Fraction(0)
    for t in range(1,R+1):
        v={}
        for i,m in u.items():
            for j in adj[i].values():v[j]=v.get(j,0)+m
        assert sum(v.values())==(2*d)**t
        S+=Fraction(v.get(0,0),(2*d)**t)
        u=v
        if S>=1:break
    return len(adj),t,S
for d,R in [(1,6),(2,38),(3,16)]:
    n,t,s=build(d,R,440)
    assert all(build(d,R,i)==(n,t,s) for i in (17,3))
    assert t==R and (s>=1)==(d<3)
    print('rank, nodes, depth, return',d,n,t,float(s))
