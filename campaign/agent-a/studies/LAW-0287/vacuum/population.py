"""All placements of the specified split graph, including integer centers."""
from itertools import product,combinations
from collections import defaultdict,Counter
from math import comb
def bitvec(c):return tuple((c>>k)&1 for k in range(4))
old=[1,2,4,8,14,13,11,7]
oldsites={tuple(2*k for k in bitvec(o)):j for j,o in enumerate(old)}
centers=[tuple(2*k for k in bitvec(c)) for c in range(16) if c.bit_count()%2==0]
centers.extend(tuple(1+2*k for k in bitvec(c)) for c in range(16))
rays=list(product([-1,1],repeat=4))+[tuple(s*2*(k==i) for k in range(4)) for i in range(4) for s in (-1,1)]
reach=defaultdict(list)
for i,c in enumerate(centers):
    for r in rays:
        d=tuple((x+y)%4 for x,y in zip(c,r))
        if d in oldsites:reach[i,oldsites[d]].append(r)
def facets(mask):
    return [i+4*((mask>>i)&1) for i in range(4)]
def integer(mask):
    result=[]
    for i in range(8):
        cols=[len(reach[i,j]) for j in facets(mask)]
        if all(cols):
            assert cols==[2]*4
            result.append(i)
    assert len(result)==1-mask.bit_count()%2
    return result
def mixed(mask,p):
    choices=defaultdict(Counter)
    for i in integer(mask)+list(range(8,24)):
        for rays in product(*(reach[i,j] for j in facets(mask))):
            u,v=[rays[j] for j in p]
            d=tuple(a-b for a,b in zip(u,v))
            assert sum(x*x for x in d)==8
            choices[d][i]+=1
    assert len(choices)==4
    for row in choices.values():
        assert sum(i>=8 for i in row)==4
        for i,n in row.items():assert n==(4 if i<8 else 1)
        for i,j in combinations(row,2):
            yield (i,j),row[i]*row[j]
def count(h,p,q):
    hist=Counter()
    a=h^sum(1<<i for i in q)
    b=h^sum(1<<i for i in p)
    assert len(set(integer(h)+integer(15^h)+integer(a)+integer(b)))==4*(1-h.bit_count()%2)
    for (u,r),(v,s) in product(mixed(a,p),mixed(b,q)):
        if set(u)&set(v):continue
        free=16-sum(i>=8 for i in u+v)
        for A in range(1+len(integer(h))):
            for B in range(1+len(integer(15^h))):
                hist[A+B+free-12]+=r*s*comb(free,3-A)*comb(free-3+A,2-B)*16**(A+B)
    return tuple(hist[i] for i in range(5))
counts=Counter()
for h in range(16):
    for j in (1,2,3):
        p=[0,j]
        q=[k for k in range(4) if k not in p]
        record=count(h,p,q)
        if not h:assert record[0]==3421440
        counts[record]+=1
for record,n in sorted(counts.items()):print(n,'cases by number of integer centers',record)
total=sum(n*sum(record) for record,n in counts.items())
print('placements',total,'numerator',total*208728)
