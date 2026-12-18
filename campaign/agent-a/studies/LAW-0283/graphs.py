"""Enumerate quotient graphs, reduce by signed permutations of four antipodal pairs."""
from itertools import product,permutations,combinations
from math import factorial as fac,prod,comb
from collections import Counter,defaultdict
from functools import cache
from count import configs
ax=[1<<i for i in range(4)]
even=[i for i in range(16) if i.bit_count()%2==0]
odd=[i for i in range(16) if i not in even]
def oid(y):
    return ax.index(y if y in ax else y^15)+4*(y not in ax)
def old(mask):return [i+4*(mask>>i&1) for i in range(4)]
ints={sum((1<<(oid(c^a)%4)) for a in ax if oid(c^a)>=4):i for i,c in enumerate(even)}
assert len(ints)==8 and all(not i.bit_count()%2 for i in ints)
def iq(p,x):return sum((x>>p[j]&1)<<j for j in range(4))
trans=[(p,[iq(p,x)^h for x in range(16)]) for p in permutations(range(4)) for h in range(16)]
def classes(n):
    remaining=set(configs(n))
    while remaining:
        base=min(remaining)
        images=[]
        for p,g in trans:
            ordered=sorted((g[b],i) for i,b in enumerate(base))
            im=tuple(a for a,i in ordered)
            if im in remaining:
                images.append((im,p,tuple(i for a,i in ordered)))
                remaining.remove(im)
        yield base,images

def partitions(base,m):
    # Each row partitions into two red and two blue edges.
    nn=len(base);adj=[[] for _ in range(2*m)]
    rows=list(map(old,base))
    choices=list(combinations(range(4),2))
    out=Counter()
    slots=[[0]*m for _ in range(nn+1)]
    for i in reversed(range(nn)):
        for v in range(m):slots[i][v]=slots[i+1][v]+(v in rows[i])
    def visit(i):
        if i==nn:
            paths=loops=0;holes=[];pairs=[];matrix=[0]*(nn*nn)
            seen=set()
            for x in (range(2*m) if nn==m else ()):
                if x in seen:continue
                if not adj[x]:raise ValueError('empty lift')
                y=x;cycle=[]
                while y not in seen:
                    seen.add(y)
                    row,z=adj[y][0]
                    if z in seen and z!=x or cycle and row==cycle[-1][0]:
                        if len(adj[y])==1:break
                        row,z=adj[y][1]
                    cycle.append((row,y%m,z%m));y=z
                if nn==m:
                    assert y==x
                    loops+=1
                    for a,u,v in cycle:
                        for b,w,z in cycle:
                            def dot(t,s):return (int(t==s)-int(t==(s^4)))
                            matrix[a*nn+b]+=dot(u,w)-dot(u,z)-dot(v,w)+dot(v,z)
            # Open paths must start at their true endpoints. Use components.
            if nn<m:
                seen=set()
                for x in range(2*m):
                    if x in seen:continue
                    stack=[x];ends=[]
                    while stack:
                        v=stack.pop()
                        if v in seen:continue
                        seen.add(v)
                        if len(adj[v])==1:ends.append(v%m)
                        stack.extend(t for _,t in adj[v])
                    if ends:
                        assert len(ends)==2
                        holes.extend(ends);pairs.append(tuple(sorted(t%4 for t in ends)))
                    else:loops+=1
                assert len(pairs)==2
                out[tuple(sorted(pairs))]+=4*3**loops
            else:
                wt=3**loops
                out['W']+=wt
                for j,y in enumerate(matrix):out[j]+=wt*y
            return
        if any(len(adj[j])+slots[i][j%m]<slots[0][j%m]-2 for j in range(2*m)):return
        a=rows[i]
        for r,s in choices:
            t,u=[j for j in range(4) if j not in (r,s)]
            v,w,x,y=a[r],a[s],a[t]+m,a[u]+m
            if any(len(adj[j])>=2 for j in (v,w,x,y)):continue
            adj[v].append((i,w));adj[w].append((i,v));adj[x].append((i,y));adj[y].append((i,x))
            visit(i+1)
            for j in (v,w,x,y):adj[j].pop()
    visit(0)
    if nn==m:
        assert all(sum(out[a*nn+b] for b in range(nn))==0 and out[a*nn+a]==4*out['W'] for a in range(nn))
    return out
def assignments(z):
    # choose integer centers, then inject unlabelled residual rows into 16 half centers
    hist=Counter(z)
    cand=sorted(set(z)&ints.keys())
    for bits in range(1<<len(cand)):
        chosen=[v for a,v in enumerate(cand) if bits>>a&1]
        subset=sum(1<<ints[v] for v in chosen)
        half=len(z)-len(chosen)
        multiplicity=16**len(chosen)*fac(16)//fac(16-half)//prod(fac(n-(v in chosen)) for v,n in hist.items())
        yield subset,half,multiplicity,[z.index(v) for v in chosen]
def total():
    for n in [3,4]:
        print(n,partitions([0]*n,4))
    for n in [7,8]:
        print(n,len(list(classes(n))))
        for base,images in classes(n):
            a=partitions(base,8)
            data=[a['W']]+[a[j] for j in range(64)] if n==8 else [sum(v for pair,v in a.items() if (0,k) in pair) for k in [1,2,3]]
            assert (sum(data)==sum(a.values()))
            print(''.join(format(x,'x') for x in base),len(images),*data)
if __name__=='__main__':total()
