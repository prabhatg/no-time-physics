from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F
from math import factorial,prod
from local import moment,delta,mu,bare,ANGULAR,power,graph_coeff

def canonical(s,e,f):
    out=[]
    for a,b in [(e,f),(f,e)]:
        for p,q in product((a,a[::-1]),(b,b[::-1])):
            seen={0:0}; leaf=0; external=s
            for i in p+q:
                if i in seen:continue
                if i<=s: leaf+=1;seen[i]=leaf
                else: external+=1;seen[i]=external
            out.append((tuple(map(seen.get,p)),tuple(map(seen.get,q))))
    return min(out)

def independent(counts):
    # M² for the doubled graph. Two matchings, with chosen chiral orientations.
    edges=[]
    for (i,j),k in counts.items():
        masks=[(1<<(4*a+2*c))|(1<<(4*b+2*c+1)) for a,b in [(i,j),(j,i)] for c in (0,1)]
        edges.append([sum(t) for t in combinations(masks,k)])
    def visit(n,used):
        if n==len(edges):return 1
        return sum(visit(n+1,used|m) for m in edges[n] if not m&used)
    return visit(0,0)

def correction(s,e,f):
    if e==f:return 0
    if s==4 and set(e+f)=={1,2,3,4}:return 4
    common=set(e)&set(f)
    if len(common)!=1 or min(common)<=s:return 0
    return (2*factorial(2)//factorial(4-s)
            if all(1<=i<=s for i in set(e)^set(f)) else 0)

def connected(s,e,f):
    nodes=set(range(s+1))
    for _ in range(2):
        for b in (e,f):
            if nodes.intersection(b):nodes.update(b)
    return nodes.issuperset(e+f)

for s in (2,4):
    rays=list(combinations(range(s+5),2))
    rows=sorted(set(canonical(s,e,f) for e,f in combinations_with_replacement(rays,2)))
    assert moment(s)=={2:F(16,25),4:F(8,25)}[s]
    print('size',s,'rows',len(rows),'activity',moment(s))
    print('e f doubled-matching cycle-excess moment mean-shift-e mean-shift-f covariance-shift')
    for e,f in rows:
        counts=power(s,(e,f))
        base=independent(counts)
        extra=correction(s,e,f)
        assert graph_coeff(counts)==base+extra,(s,e,f,base,extra,graph_coeff(counts))
        radial=prod(4**k*factorial(k)*factorial(k+1) for k in counts.values())
        assert moment(s,(e,f))==ANGULAR[s]*(base+extra)*radial
        assert bare(e,f)==moment(0,(e,f))-1024
        d=delta(s,e,f)
        if not connected(s,e,f):assert d==0
        assert d==delta(s,f[::-1],e[::-1])
        print(''.join(map(str,e)),''.join(map(str,f)),base,extra,moment(s,(e,f)),mu(s,e),mu(s,f),d)
    for e,f in combinations_with_replacement(rays,2):
        a,b=canonical(s,e,f)
        assert delta(s,e,f)==delta(s,a,b)
