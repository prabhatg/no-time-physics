from color import F,Counter,split
from itertools import combinations_with_replacement
import numpy as np
from functools import cache
rng=np.random.default_rng(215523)

def order(n):
    r=1<<52
    pts=[]
    while len(pts)<n:
        t,x,y,z=map(int,rng.integers(-r,r,size=4))
        if (r-abs(t))**2>x*x+y*y+z*z:
            pts.append((t,x,y,z))
    pts=[(-r,0,0,0)]+sorted(pts)+[(r,0,0,0)]
    relation=[set() for p in pts]
    for j,q in enumerate(pts):
        for i,p in enumerate(pts[:j]):
            if (q[0]-p[0])**2>sum((a-b)**2 for a,b in zip(p[1:],q[1:])):
                relation[i].add(j)
    return [a-set().union(*(relation[j] for j in a)) for a in relation]
def score(graph):
    @cache
    def paths(i):
        if i==len(graph)-1:return [(i,)]
        return [(i,)+p for j in graph[i] for p in paths(j)]
    ps=paths(0)
    lens=Counter(len(p)-1 for p in ps)
    splits=Counter()
    edges=[set(zip(p,p[1:])) for p in ps]
    verts=[set(p) for p in ps]
    for i,j in combinations_with_replacement(range(len(ps)),2):
        k=len(verts[i]&verts[j])-1-len(edges[i]&edges[j])
        splits[k,len(ps[i])+len(ps[j])-4]+=2 if i!=j else 1
    rows=[]
    for t in (1,F(1,2),-1):
        def propagate(power):
            a=[F(0)]*len(graph)
            for i,N in enumerate(graph):
                for j in N:
                    a[j]+=1 if i==0 else a[i]*(-t)**power
            return a[-1]
        u,m,b=[propagate(z) for z in (1,2,3)]
        assert all(sum(count*(-t)**((l-1)*z) for l,count in lens.items())==ans for z,ans in enumerate((u,m,b),1))
        def second(c):
            return sum(n*(t**(2*j))*split(k,c) for (k,j),n in splits.items())
        h=second(F(1,3))
        z=second(F(1))
        assert second(F(0))==m*m<=h<=z
        rows.append((u,m,b,h,z))
    return len(ps),rows
if __name__=='__main__':
    controls=[[set(),set()],[{1},set()],[{1},{2},{3},set()],[{1,2},{3},{3},set()],[{1,2},{4},{3},{4},set()]]
    # all path pairs count twice except diagonal.
    for g in controls:print(score(g))
    samples=[score(order(int(rng.poisson(48)))) for i in range(128)]
    print('paths min max total',min(x for x,r in samples),max(x for x,r in samples),sum(x for x,r in samples))
    for j,t in enumerate([1,F(1,2),-1]):
        col=[r[j] for _,r in samples]
        print('t, M mean, flat M mean, B mean, B negative zero, mean relative second Haar center',
            t,sum(m for u,m,b,h,z in col)/128,sum(u*u for u,m,b,h,z in col)/128,sum(b for u,m,b,h,z in col)/128,
            sum(b<0 for u,m,b,h,z in col),sum(b==0 for u,m,b,h,z in col),
            round(sum(float(h/m**2) for u,m,b,h,z in col)/128,8),round(sum(float(z/m**2) for u,m,b,h,z in col)/128,8))
    with open('panel.csv','w') as f:
        f.write('sample,paths,t,Mflat,M,B,E2Haar,E2center\n')
        for i,(n,rows) in enumerate(samples):
            for t,(u,m,b,h,z) in zip([1,F(1,2),-1],rows):
                print(i,n,t,u*u,m,b,h,z,file=f,sep=',')
