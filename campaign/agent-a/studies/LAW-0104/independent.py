"""Redraw local incidence from scratch. Sites are (column, kind).
Words are immutable sets of nonidentity factors, powers X=1, Z=2, Y=3."""
import csv
from itertools import product
from collections import defaultdict
def verify(length,j,cut=False):
    def site(i,k):return 10*i+k
    # Local construction using absolute columns. Only contributors in a padded band are needed.
    patches=[];H=set()
    def word(sites,op):return frozenset(4*p+op for p in sites)
    def star(i,row):
        return [site(i,0)]+[site(k,1+row) for k in (i-1,i) if k>=0 and k<length]
    for i in range(max(0,j-5),min(j+7,length)+1):
        edges=[site(i,0)]
        if i<length:
            edges+=[site(i,1),site(i,2)]
            plaquette=edges+[site(i+1,0)]
            patches.append(plaquette)
            H.add(word(plaquette,1))
        for e in edges:
            for op in [1,2]:H.add(word([e],op))
        for d in range(2):
            s=star(i,d);patches.append(s);H.add(word(s,2))
        for k,t in enumerate([0,length,length//2,1]):
            if i!=t:continue
            p=site(i,k+3)
            patches.append(star(i,0)+[p])
            H.add(word([p],1))
            if k!=3:H.add(word([p],2))
            if not (cut and k==1):H.add(word([p,site(i,0)],2))
    B=set()
    for patch in patches:
        for ops in product(range(4),repeat=len(patch)):
            v=frozenset(4*p+a for p,a in zip(patch,ops) if a)
            if v:B.add(v)
    def col(v):return min(v)//40
    hit=defaultdict(set)
    Hmap={}
    for h in H:
        Hmap[h]={u//4:u%4 for u in h}
        for u in h:hit[u//4].add(h)
    tasks=defaultdict(list)
    for v in B:
        if not j-3<=col(v)<=j+5:continue
        for h in set.union(*(hit[z//4] for z in v)):
            if v in H and sorted(v)>sorted(h):continue
            d=Hmap[h]
            if sum((a//4 in d and d[a//4]!=a%4) for a in v)%2==0:continue
            a=dict(d)
            for b in v:a[b//4]=a.get(b//4,0)^(b%4)
            key=frozenset(4*i+t for i,t in a.items() if t)
            if j-1<=col(key)<=j+3:tasks[key].append((v,h) if v in H else (v,))
    # Before j, every ratio agrees and every non-H word has vanished.
    ratio={h:(h if col(h)>=j else 0) for h in H}
    unknown={v for v in B-H if col(v)>=j}
    active=list(tasks.values())
    while True:
        count=0;todo=[]
        for row in active:
            left=[t for t in row if (t[0] in unknown if len(t)==1 else ratio[t[0]]!=ratio[t[1]])]
            if len(left)>1:todo.append(left)
            if len(left)!=1:continue
            count+=1
            t=left[0]
            if len(t)==1:unknown.remove(t[0])
            else:
                a,b=map(ratio.get,t)
                for h in ratio:
                    if ratio[h]==b:ratio[h]=a
        if not count:break
        active=todo
    return not any(col(k)==j for k in unknown) and len({r for k,r in ratio.items() if col(k)<=j})==1
labels=set()
for row in csv.DictReader(open('windows.csv')):
    key=tuple(row[k] for k in ['A','R','M','B'])
    if key in labels:continue
    L,c=int(row['L']),int(row['column'])
    assert verify(L,c),(L,c,key)
    labels.add(key)
print('redrawn signatures correct',len(labels))
print('detached end column certifies',verify(5,5,True))
assert not verify(5,5,True)
