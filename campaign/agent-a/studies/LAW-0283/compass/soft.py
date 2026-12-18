"""Connected cumulant audit of the microscopic collective square on pure axial sources."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial, prod
from functools import cache
import z3
from fractions import Fraction as F

def normedge(x,y): return tuple(sorted([x,y]))

@cache
def patterns(ed):
    vertices=sorted(set(sum(ed,())))
    ids={x:i for i,x in enumerate(vertices)}
    return tuple(sorted(normedge(ids[x],ids[y]) for x,y in ed))

def moments(raw):
    return weighted(patterns(raw))

@cache
def weighted(edges):
    # graph coefficient from two complementary chiral components
    cnt=Counter(edges)
    total=0
    for split in product(*(range(max(0,t-2),min(2,t)+1) for t in cnt.values())):
        adj={}
        for ((x,y),t),s in zip(cnt.items(),split):
            for c,num in [(0,s),(1,t-s)]:
                if not num: continue
                u,v=(c,x),(c,y)
                adj.setdefault(u,[]).extend([v]*num)
                adj.setdefault(v,[]).extend([u]*num)
        if any(len(a)>2 for a in adj.values()):continue
        seen=set()
        w=1
        for a in adj:
            if a in seen:continue
            stack=[a];size=0;path=False
            while stack:
                i=stack.pop()
                if i in seen:continue
                seen.add(i);size+=1;path |= len(adj[i])==1
                stack.extend(adj[i])
            w*=2 if path else (3 if size>2 else 1)
        total+=w
    # Independent scalar matching polynomial on trees, plus closed chiral cycle correction.
    choices=[list(combinations(range(4),n)) for n in cnt.values()]
    chk=0
    for colors in product(*choices):
        occupied=[(x,c) for (u,v),col in zip(cnt,colors) for x in (u,v) for c in col]
        chk+=len(set(occupied))==len(occupied)
    deg=Counter(sum(edges,()))
    if len(edges)==4 and len(cnt)==4 and len(deg)==4 and max(deg.values())==2:chk+=2
    assert chk==total,(edges,chk,total)
    return prod(4**n*factorial(n)*factorial(n+1) for n in cnt.values())*total

@cache
def connected(edges):
    if len(edges)==1:return weighted(edges)
    val=weighted(edges)
    for sel in product((True,False),repeat=len(edges)-1):
        if all(sel):continue
        own=(edges[0],)+tuple(e for use,e in zip(sel,edges[1:]) if use)
        rest=tuple(e for use,e in zip(sel,edges[1:]) if not use)
        val-=connected(own)*weighted(rest)
    return val

def move(x,j,k):return x[:j]+(x[j]+k,)+x[j+1:]
def axis(e):return next(i for i,(x,y) in enumerate(zip(*e)) if x!=y)

def poly(d):
    # One oriented positive edge per integer site and axis, two sites per old.
    zero=(0,)*d
    sets={(((zero,move(zero,i,1))),) for i in range(d)}
    for n in range(1,5):
        c=Counter()
        for seq in sets:
            weight=2*len(set(permutations(seq[1:])))*connected(patterns(tuple(sorted(seq))))
            c[tuple(sorted(map(axis,seq)))]+=weight
        print('dim',d,'order',n,'rooted sets',len(sets),'terms',[(k,c[k]) for k in sorted(c) if k==tuple(range(len(k))) or k[0]==0 and all(k[j+1]<=k[j]+1 for j in range(n-1))])
        yield c
        if n!=4:
            sets={(s[0],)+tuple(sorted(s[1:]+(normedge(x,move(x,j,k)),))) for s in sets for x in set(sum(s,())) for j in range(d) for k in (-1,1)}

def at(c,h):return sum(v*prod(h[j] for j in k) for k,v in c.items())

def check(name,expected,*rules):
    sol=z3.Solver();sol.add(*rules)
    result=sol.check();assert result==expected
    print(name,result)

P=(1,-1,0,0);T=(1,1,-2,0)
x=(0,0,0,1);y=(1,0,1,1)
def local(origin,h):
    return {normedge(origin,move(origin,j,k)):F(v,2) for j,v in enumerate(h) for k in (-1,1) if v}
def cov(left,right):
    return sum(a*b*connected(patterns((i,j))) for i,a in left.items() for j,b in right.items())
assert cov(local(x,P),local(y,T))==128
assert cov(local(x,P),local((0,1,1,1),T))==-128
print('mixed covariance, plane flip, global interchange',128,-128,128)
a,b=z3.Reals('a b')
check('plane flip preserves cross',z3.unsat,a*b!=0,128*a*b==-128*a*b)
check('pinned to plus',z3.sat,a==1,b==0,128*a*b==-128*a*b)
p2=list(poly(2))
p4=list(poly(4))
for h in (P,T,(3,-1,-1,-1),(1,1,-1,-1)):
    result=[at(c,h) for c in p4]
    print('h',h,'kappa',result,'effective cubic and quartic',-F(result[2],6),-F(result[3],24))
    assert result[0]==0 and result[1]==1280*sum(i*i for i in h)
    if h==P:assert result==[at(c,P) for c in p2]
def third(*edges):return connected(patterns(edges))
same=third((0,1),(0,1),(0,1))
touch=third((0,1),(0,1),(0,2))
star=third((0,1),(0,2),(0,3))
path=third((0,1),(1,2),(2,3))
print('third cumulants same touch star path',same,touch,star,path)
coef=same-6*touch+4*star+6*path
assert coef==32768
for h in product(range(-2,3),repeat=4):
    if sum(h):continue
    assert at(p4[2],h)==2*coef*sum(v**3 for v in h)
print('κ3 =',coef,'sum over edges of matched weights cubed')
def mixed(first,second,ref):
    # A common plus field on x3,x4=ref, versus two fixed compact orthogonal fields.
    r=0
    for i,a in first.items():
        for j,b in second.items():
            sites=set(i+j)
            support=set(sites)
            for v in sites:
                for u in range(4):
                    for m in (-1,1):support.add(move(v,u,m))
            for v in support:
                if v[2:]!=ref:continue
                for u in (0,1):
                    e=normedge(v,move(v,u,1))
                    r+=a*b*P[u]*third(e,i,j)
    return r
for v in (move(x,0,1),move(x,1,1),move(x,0,2),y):
    print('mixed cubic',x,v,mixed(local(x,T),local(v,T),x[2:]))
assert mixed(local(x,T),local(move(x,0,1),T),x[2:])==8704
assert mixed(local(x,T),local(move(x,1,1),T),x[2:])==-8704
assert at(p4[3],P)==-23789568
assert [at(p4[k],(3,-1,-1,-1)) for k in (2,3)]==[1572864,-791543808]
