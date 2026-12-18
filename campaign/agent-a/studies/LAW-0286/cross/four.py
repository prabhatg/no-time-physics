"""Four old sites, independent center rows in the two Cauchy-Binet replicas."""
from itertools import product, permutations, combinations
from collections import defaultdict,Counter
from functools import lru_cache
from fractions import Fraction as F
from math import prod
# Edges are coded o ordinary, c coherent, . absent. The left and right pairs
# of a coherent row refer to independent transport matrices.
def parity(cols):
    return sum(a>b for i,a in enumerate(cols) for b in cols[i+1:])%2
@lru_cache(None)
def local(row):
    degree=row.count('o')+row.count('c')//2
    if degree>2:return {}
    allowed=[j for j in range(8) if row[j//2]!='.']
    quotas=tuple('.co'.index(v) for v in row)
    out=defaultdict(F)
    for chosen in combinations(range(2),degree):
        terms=defaultdict(list)
        for cols in permutations(allowed,degree):
            multiplicity=tuple(sum(j//2==v for j in cols) for v in range(4))
            if any(a>b for a,b in zip(multiplicity,quotas)):continue
            terms[multiplicity].append(cols)
        for key,sets in list(terms.items()):
            residual=tuple(a-b for a,b in zip(quotas,key))
            for x,y in product(sets,terms.get(residual,())):
                w=(-1)**(parity(x)+parity(y))
                samples=defaultdict(list)
                for dual,cols in enumerate((x,y)):
                    for i,j in zip(chosen,cols):
                        # Haar blocks are shared only between paired coherent entries
                        samples[j//2 if row[j//2]=='o' else 4+j//4].append((i,j%2,dual))
                for (a,b,s),(c,d,t) in samples.values():
                    if s!=t:
                        if a!=c or b!=d:w=0
                    else:
                        if a==c or b==d:w=0
                        elif a!=b:w=-w
                if w:out[sum(1<<j for j in x),sum(1<<j for j in y)]+=F(w,2**len(samples))
    return {k:v for k,v in out.items() if v}
@lru_cache(None)
def signed(x,y):
    return (-1)**sum((x>>(i+1)).bit_count() for i in range(8) if y>>i&1)
@lru_cache(None)
def sector(rows):
    start={(0,0):1}
    for pieces in sorted(map(local,rows),key=len):
        nxt=defaultdict(F)
        for (x,y),u in start.items():
            for (a,b),v in pieces.items():
                if not (x&a or y&b):
                    nxt[x|a,y|b]+=u*v*signed(x,a)*signed(y,b)
        start=nxt
    ans=start.get((255,255),F(0))
    assert ans.denominator==1
    return int(ans)
def evaluate(pattern):
    bins=defaultdict(Counter)
    # Weight-two ordinary assignments split according to old-site saturation.
    ordinary=[[i for i,r in enumerate(pattern) if r[j]=='o'] for j in range(4)]
    options=[range(2) if any(row[j]=="c" for row in pattern) else (None,) for j in (0,2)]
    for l,r in product(*options):
        if 'cccc' in pattern and l!=r:continue
        lanes=[l,l,r,r]
        for first in product(*(combinations(col,2 if u is None else 1+u) for col,u in zip(ordinary,lanes))):
            weights=[]
            for k in [0,1]:
                def tag(i,j,v):
                    if v=='c':
                        return v if lanes[j]==k else '.'
                    return v if (i in first[j])==(k==0) else '.'
                chosen=[''.join(tag(i,j,v) for j,v in enumerate(row))
                        for i,row in enumerate(pattern)]
                weights.append(sector(tuple(sorted(chosen))))
            bins[l,r][prod(weights)]+=1
    print('centers',*pattern)
    for lr,b in bins.items():print(lr,sorted(b.items()),sum(v*k for k,v in b.items()))
    return sum(v*k for b in bins.values() for k,v in b.items())
for pattern,want in [
    (('oooo','ccoo','ccoo','oocc','oocc'),0),
    (('oooo','oooo','ccoo','oocc','cccc'),408),
    (('oooo','oooo','oooo','cccc','cccc'),0),
    (('oooo','oooo','ccoo','ccoo','oo..'),-276),
    (('oooo','oooo','oooo','oo..','..oo'),1326),
    (('oooo','oooo','oooo','oooo'),2106),
]:
    ans=evaluate(pattern)
    print('total',ans)
    assert ans==want
