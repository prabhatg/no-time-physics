from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow,breadth_first_order
import numpy as np
from common import intervals
from sprinkle import paired
from collections import Counter
from csv import DictReader
def solve(L,t,vertex):
    n=len(L)
    # v-in mapped to v, v-out to n+v. Edge cuts permit internal splits
    # with unbounded capacity. Vertex cuts allow split only.
    x,y=np.where(L)
    G=np.zeros((2*n,2*n),dtype=np.int32)
    G[n+x,y]=n+1 if vertex else 1
    ids=np.arange(n)
    G[ids,n+ids]=1 if vertex else n+1
    C=csr_matrix(G)
    result=maximum_flow(C,n,t)
    f=result.flow.toarray()
    paths=[]
    A=np.maximum(f,0)
    for i in range(result.flow_value):
        p=[0]
        v=n
        while v!=t:
            w=int(np.flatnonzero(A[v])[0]); A[v,w]-=1
            if w<n:p.append(w)
            v=w
        paths.append(p)
    assert np.sum(A)==0
    H=G-f
    src=np.zeros(2*n,dtype=bool)
    src[breadth_first_order(csr_matrix(H>0),n,return_predecessors=False)]=True
    i,j=np.where((G>0)&src[:,None]&~src[None,:])
    assert G[i,j].sum()==len(paths)
    cut=sorted([(int(u%n),int(v%n)) for u,v in zip(i,j)])
    # Independent path packing and reachability after removing the cut
    assert all(u==v if vertex else L[u,v] for u,v in cut)
    assert len(cut)==len(paths)
    check(L,t,paths,vertex)
    reach=np.zeros(n,dtype=bool);reach[0]=True
    for u in range(n):
        if reach[u] and (u,u) not in cut:
            for v in np.flatnonzero(L[u]):
                if (u,v) not in cut:reach[v]=True
    assert not reach[t]
    return paths,cut
def check(L,t,paths,vertex):
    assert all(p[0]==0 and p[-1]==t and all(L[u,v] for u,v in zip(p,p[1:])) for p in paths)
    edges=[(u,v) for p in paths for u,v in zip(p,p[1:])]
    assert len(set(edges))==len(edges)
    ids=[v for p in paths for v in p[1:-1]]
    if vertex:assert len(set(ids))==len(ids)
def fmt(paths):return '/'.join('.'.join(map(str,p)) for p in paths) or '-'
stats=Counter()
old={}
for line in open('sources.log'):
    a=line.split()
    if a[0].isdigit():
        n,r,N,m=map(int,a[:4]);old[n,r]=m
for row in DictReader(open('panel.csv')):
    if row['d']!='4' or row['mode']!='poisson':continue
    n,r=int(row['n']),int(row['r'])
    P,R,g,_=paired(4,n,r)
    N=len(P)
    assert N==int(row['N'])
    assert [sum(g==j) for j in range(6)]==[int(row['h'+j]) for j in 'ASMCEH']
    L=R & (intervals(R)==0)
    k=L[0].astype(int)@L
    assert int(sum(k>=6))==old[n,r]
    if k.max()>=6:
        t=int(np.flatnonzero(k>=6)[0])
        p=[[0,int(x),t] for x in np.flatnonzero(L[0]&L[:,t])[:6]]
        check(L,t,p,True)
        print('original',n,r,t,fmt(p))
        stats[int(r!=0)]+=np.array([1,1,1,1]);continue
    bests=[]
    for vertex in [True,False]:
        best=(-1,-1,[])
        # Unreachable sinks have no paths. Direct covers have exactly one path.
        for t in np.flatnonzero(R[0]&~L[0]):
            paths,cut=solve(L,int(t),vertex)
            print('cut',n,r,int(vertex),t,len(paths),fmt(cut),fmt(paths))
            if len(paths)>best[0]:best=len(paths),int(t),paths
        print('rescue',n,r,'vertex' if vertex else 'edge',int(k.max()),best[0],best[1],fmt(best[2][:6]))
        bests.append(int(best[0]>=6))
    stats[int(r!=0)]+=np.array([1,0,*bests])
for x,v in sorted(stats.items()):print('summary',x,*v)
