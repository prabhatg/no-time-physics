"""Reads only an anonymous adjacency map and endpoint keys from stdin."""
import json
import sys
from itertools import product
from collections import deque


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def add(x,y,k=1):
    return tuple(a+k*b for a,b in zip(x,y))


def triangular(rows):
    # Unimodular row operations on closed walks. Keep positive pivots.
    rows = sorted(rows)
    basis = []
    for i in range(3):
        while True:
            nz = [r for r in rows if r[i]]
            check(nz, "rank")
            p = min(nz, key=lambda r: abs(r[i]))
            rows.remove(p)
            if p[i] < 0:
                p = tuple(-x for x in p)
            rows = [add(r,p,-(r[i]//p[i])) for r in rows]
            if not any(r[i] for r in rows):
                basis.append(p)
                break
            rows.append(p)
    return basis


def decode(adjacency, pairs):
    graph = [set(t) for t in adjacency]
    for u,ns in enumerate(graph):
        check(len(ns)==len(adjacency[u])==4 and u not in ns and
              all(u in graph[v] for v in ns),"flags")
    order = [0]
    seen = {0}
    for u in order:
        for v in graph[u]-seen:
            order.append(v)
            seen.add(v)
    check(len(seen)==len(graph),"disconnected")

    # Union directed arcs with arcs known to point in the same direction.
    parent = {(u,v):(u,v) for u in order for v in graph[u]}
    def find(p):
        while parent[p]!=p:
            parent[p]=parent[parent[p]]
            p=parent[p]
        return p
    def join(a,b):
        parent[find(a)]=find(b)
    def visit(path):
        if len(path)==6:
            if path[0] in graph[path[-1]] and path[1]<path[-1]:
                for i in range(6):
                    a,b,c,d,e,f = path[i:]+path[:i]
                    join((a,b),(e,d))
                    turns[b][a].add(c)
            return
        for q in graph[path[-1]]:
            if q>path[0] and q not in path:
                visit(path+[q])
    turns = [{a:set() for a in ns} for ns in graph]
    for u in order:
        visit([u])
    for u in order:
        for v in graph[u]:
            # Include both senses of all turns.
            used=turns[u][v] | {w for w in graph[u] if v in turns[u][w]}
            other=graph[u]-used-{v}
            check(len(other)==1,"turns")
            join((v,u),(u,other.pop()))
    step={}
    for u,v in parent:
        a,b=find((u,v)),find((v,u))
        if a not in step:
            check(a!=b and b not in step and len(step)<6,"axes")
            w=tuple(int(i==len(step)//2) for i in range(3))
            step[a],step[b]=w,tuple(-x for x in w)
        check(b in step and add(step[a],step[b])==(0,0,0),"orientation")
    lifts={0:(0,0,0)}
    loops=set()
    for u in order:
        for v in graph[u]:
            x=add(lifts[u],step[find((u,v))])
            loops.add(add(x,lifts.setdefault(v,x),-1))
    basis=triangular(loops)
    check(3*basis[0][0]*basis[1][1]*basis[2][2]==4*len(graph),"index")
    def mod(x):
        for i,p in enumerate(basis):
            x=add(x,p,-(x[i]//p[i]))
        return x
    check(len({mod(x) for x in lifts.values()})==len(graph),"collisions")
    targets=[mod(add(lifts[u],lifts[v],-1)) for u,v in pairs]
    # Enumerate integer balls until each queried class is represented.
    wanted=set(targets)
    best={}
    R=2
    while wanted:
        for x in product(range(-R,R+1), repeat=3):
            d=sum(i*i for i in x)
            if d<=R*R:
                k=mod(x)
                if k in wanted and d<best.get(k,d+1):
                    best[k]=d
        wanted.difference_update(best)
        R*=2
    return [best[t] for t in targets]


if __name__=="__main__":
    try:
        print(json.dumps(decode(*json.load(sys.stdin))))
    except ValueError as exc:
        print(json.dumps(str(exc)))
