"""Independent Oxford check. No import from LAW-0152. Census via reverse occupancy orbits."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict, deque
from hashlib import sha256
from pathlib import Path
import csv, sys

source=Path(sys.argv[1] if len(sys.argv)>1 else '../charges.csv')
assert sha256(source.read_bytes()).hexdigest()=='c71d5ea33d7c2bf3a0604b0913d8622c7512cbd61922eb0c854b7d4cf986cc29'
items=defaultdict(list)
for r in csv.DictReader(source.open()):
    if not r['row'].isdigit() or not r['T']:continue
    key=tuple(tuple(r[k].split()) for k in ('T','F','H','S','uncertain'))
    items[key].append(r['row'])
print('rows',sum(map(len,items.values())),'input patterns',len(items))

def ancestors(target, arrows):
    # Starting from target, replace one a with b, the inverse of inserting S_ab.
    # Nonnegative occupations suffice since a flow splits into token paths plus cycles.
    found={target:0}
    todo=deque([target])
    while todo:
        w=todo.popleft()
        for a,b in arrows:
            if a not in w:continue
            v=''.join(sorted(w.replace(a,b,1)))
            if v not in found:
                found[v]=found[w]+1
                todo.append(v)
    return found

I=range(3)
P=list(permutations(I))
def full(M):
    return any(all((i,p[i]) in M for i in I) for p in P)
def word(*letters):
    return ''.join(sorted(''.join(letters)))
def score(T,F,H,S):
    top=ancestors('12345',S)
    u,d=set(),set()
    both={}
    for h in set(H):
        two=ancestors(h,S)
        U={(i,j) for i,j in product(I,repeat=2) if word(T[i],T[j]) in two}
        D={(i,j) for i,j in product(I,repeat=2) if word(T[i],F[j],h) in top}
        u.update(U)
        d.update(D)
        if not (full(U) and full(D)):continue
        direct=tuple(two.get(word(f),-1) for f in F)
        reverse=tuple(ancestors(word(f),S).get(h,-1) for f in F)
        tff=min((top[word(T[i],F[j],F[k])] for i in I for j,k in combinations(I,2)
                 if word(T[i],F[j],F[k]) in top),default=-1)
        tttf=min((top[word(T[i],T[j],T[k],F[l])] for i,j,k,l in product(I,repeat=4)
                  if len({i,j,k})>1 and word(T[i],T[j],T[k],F[l]) in top),default=-1)
        both[h]=(direct,reverse,tff,tttf)
    return full(u),full(u) and full(d),both

def indicator(both):
    assert len(both)==1
    (f,r,t,q),=both.values()
    return (sum(a>=0 for a in f),sum(a>=0 for a in r),sum(a>=0 and b>=0 for a,b in zip(f,r)),t>=0,q>0)

counts=Counter()
all_hist=Counter()
sub_hist=Counter()
weighted=Counter()
cases=[]
for (T,F,H,S,O),rows in items.items():
    A=S+O
    u,d,both=score(T,F,H,A)
    counts[(u,d,bool(both))]+=len(rows)
    if d:cases.append((T,F,H,A,rows))
    if both:all_hist[indicator(both)]+=len(rows)
print('upper up, union both, single both',sorted(counts.items()))
print('all direct, reverse, mutual, TFF, positive TTTF',sorted(all_hist.items()))
print('union candidates',len(cases))
n=0
for T,F,H,A,rows in cases:
    for k in range(len(A)+1):
        for S in combinations(A,k):
            n+=1
            u,d,both=score(T,F,H,S)
            if not both:continue
            key=indicator(both)
            sub_hist[key]+=1
            weighted[key]+=len(rows)
print('VEV supports tested',n)
print('sub direct, reverse, mutual, TFF, positive TTTF',sorted(sub_hist.items()))
print('weighted',sorted(weighted.items()))
assert counts[True,True,True]==305 and sum(sub_hist.values())==376
assert all(key[0] and key[3] and key[4] for key in sub_hist)
T,F,H,S=('2',)*3,('12',)*3,('34',),tuple('12 21 24 25 35 45 51'.split())
print('orientation counterexample on 243',score(T,F,H,S))
