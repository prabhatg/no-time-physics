"""Adapt the two-replica row integral of LAW-0286/cross/four.py to eight old sites.
Restrict to saturated color degrees before contraction. See README.md."""
from itertools import product, permutations, combinations
from collections import defaultdict,Counter
from functools import lru_cache
from fractions import Fraction as F
from math import prod
def parity(cols):
    return sum(a>b for i,a in enumerate(cols) for b in cols[i+1:])%2
@lru_cache(None)
def local(row):
    degree=row.count('o')+row.count('c')//2
    if degree>2:return {}
    allowed=[j for j in range(16) if row[j//2]!='.']
    quotas=tuple('.co'.index(v) for v in row)
    out=defaultdict(F)
    for chosen in combinations(range(2),degree):
        terms=defaultdict(list)
        for cols in permutations(allowed,degree):
            multiplicity=tuple(sum(j//2==v for j in cols) for v in range(8))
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
                        samples[j//2 if row[j//2]=='o' else 8+j//4].append((i,j%2,dual))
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
    return (-1)**sum((x>>(i+1)).bit_count() for i in range(16) if y>>i&1)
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
    ans=start.get((65535,65535),F(0))
    assert ans.denominator==1
    return int(ans)

def geometry():
    # mask c adds to (1/2,...,1/2). A signed half-unit ray reaches
    # each prescribed target modulo 2. Compute integer coordinates doubled.
    old=[1,2,4,8,14,13,11,7]
    def ray(c,j):return tuple(1 if ((c^old[j])>>k)&1 else -1 for k in range(4))
    def possibilities(i):
        rows=defaultdict(set)
        for c in range(16):
            a,b=ray(c,i),ray(c,i+1)
            displacement=tuple(v-u for u,v in zip(a,b))
            assert sum(q*q for q in displacement)==8
            rows[displacement].add(c)
        return rows
    groups=[possibilities(i) for i in (0,2)]
    for g in groups:assert len(g)==4 and all(len(a)==4 for a in g.values())
    count=0
    for a,b in product(*[g.values() for g in groups]):
        for C,D in product(combinations(a,2),combinations(b,2)):
            if set(C)&set(D):continue
            if not count:
                print('mixed centers',C,D,'remaining half centers',sorted(set(range(16))-set(C)-set(D)))
                for ctr in (*C,*D):
                    ids=[0,1,6,7] if ctr in C else [4,5,2,3]
                    rays=[ray(ctr,j) for j in ids]
                    assert all(sum(a*b for a,b in zip(x,y))==0 for x,y in combinations(rays,2))
                    print('half',ctr,'old IDs',ids,'rays',rays)
            count+=1
    from math import comb
    print('ordered chord type assignments to disjoint unordered pairs of half centers',count)
    return count*comb(12,3)*comb(9,2)

def evaluate(pattern):
    # Lift 0 assignments by center. Full V has two spokes per lift.
    # Mixed center has 0 or 1 ordinary in its coherent lift. Globally
    # the degree constraints on B fix an upper bound of two per old column.
    bins=Counter()
    for l,r in product(range(2),repeat=2):
        lanes=[l,l,r,r,None,None,None,None]
        left=[1+u if u is not None else 2 for u in lanes]
        work=[[],[]]
        def visit(i):
            if i==len(pattern):
                if any(left):return
                keys=tuple(tuple(sorted(rows)) for rows in work)
                bins[l,r]+=prod(sector(k) for k in keys)
                return
            row=pattern[i]
            linear=[j for j,v in enumerate(row) if v=='c']
            ordinary=[j for j,v in enumerate(row) if v=='o']
            for size in range(len(ordinary)+1):
                if any((size if k==0 else len(ordinary)-size)+sum(lanes[j]==k for j in linear)//2>2 for k in (0,1)):continue
                for chosen in combinations(ordinary,size):
                    if any(left[j]==0 for j in chosen):continue
                    for j in chosen:left[j]-=1
                    for k in (0,1):
                        work[k].append(''.join(v if (lanes[j]==k if v=='c' else (j in chosen)==(k==0)) else '.' for j,v in enumerate(row)))
                    visit(i+1)
                    for k in (0,1):work[k].pop()
                    for j in chosen:left[j]+=1
        visit(0)
        print('lifts',l,r,bins[l,r],flush=True)
    return bins

if __name__=='__main__':
    placements=geometry()
    print('placements on half centers, fixed classes and masks',placements,flush=True)
    b=evaluate(['oooo....']*3+['....oooo']*2+['cc....oo']*2+['..ccoo..']*2)
    print('core',sum(b.values()),'selected numerator',placements*sum(b.values()))
