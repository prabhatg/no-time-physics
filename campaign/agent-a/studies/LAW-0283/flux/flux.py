"""All connected phase harmonics through K^8 on the infinite forward grid."""
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,permutations,combinations
from functools import cache
import z3
O=(0,)*4
A=F(4,75)
act={(1,1,0,0):A,(1,1,1,1):F(16,1875),(2,1,1,0):F(16,1875),(2,2,0,0):F(8,675)}
T={p:w for k,w in act.items() for p in set(permutations(k))}
I=list(range(4))
def shift(x,d,s=1):
    y=list(x);y[d]+=s;return tuple(y)
def neighbors(x):
    for i in I:
        for s in [1,-1]:yield shift(x,i,s)
def cycles(n):
    # Exactly one unoriented rooted walk starting at the lexicographic minimum.
    def dfs(c):
        if len(c)==n:
            if c[1]<c[-1] and O in neighbors(c[-1]):yield c
            return
        for t in neighbors(c[-1]):
            if t>O and t not in c and sum(map(abs,t))<=n-len(c):yield from dfs(c+(t,))
    yield from dfs((O,))
def edges(c):
    K=defaultdict(list)
    for x,y in zip(c,c[1:]+c[:1]):
        if x>y:x,y=y,x
        i=next(i for i in I if x[i]!=y[i])
        assert shift(x,i)==y
        K[x].append(i)
    return K
def orbit(c):
    def key(p):
        z=[tuple(x[i] for i in p) for x in c];root=min(z)
        z=z[z.index(root):]+z[:z.index(root)]
        if z[1]>z[-1]:z=z[:1]+z[:0:-1]
        return tuple(tuple(x[i]-root[i] for i in I) for x in z)
    return min(key(p) for p in permutations(I))
def word(c):
    w=''
    for x,y in zip(c,c[1:]+c[:1]):
        i=next(i for i in I if x[i]!=y[i])
        w+=('abcd' if x<y else 'ABCD')[i]
    return w
def place(x,k):
    return {(x,shift(x,i)):k[i] for i in I if k[i]}
def lifts(D,c):
    # Force target cycle on red. Residual occupations split across lifts.
    total=0
    for red in product(*(range(1+v) for v in D.values())):
        f=1
        for t in [0,1]:
            deg=Counter();g=defaultdict(list)
            for ((u,v),k),j in zip(D.items(),red):
                n=(k-j if t else j)
                if n:
                    deg[u]+=n;deg[v]+=n;g[u].append(v);g[v].append(u)
            if any(v>2 or (t==0 and x in c) for x,v in deg.items()):
                f=0;break
            # The only non-tree allowed here is one isolated doubled edge.
            seen=set()
            for x in deg:
                if x in seen:continue
                stack=[x];part=[]
                while stack:
                    y=stack.pop()
                    if y in seen:continue
                    seen.add(y);part.append(y);stack.extend(g[y])
                if all(deg[u]==2 for u in part):assert len(part)==2
                else:f*=2
        total+=f
    return total
def colors(D,c):
    # Independent replay of residual weights by four distinguishable matchings.
    taken=Counter({x:3 for x in c})
    items=list(D.items())
    def count(i):
        if i==len(items):return 1
        (x,y),k=items[i];z=taken[x]|taken[y];t=0
        for j in combinations([1<<a for a in I if not (z>>a)&1],k):
            m=sum(j)
            taken[x]^=m;taken[y]^=m;t+=count(i+1);taken[x]^=m;taken[y]^=m
        return t
    return count(0)
def check(D,c):
    a=lifts(D,c);b=colors(D,c)
    assert a==b
    return a
def score(c):
    K=edges(c)
    # choose all local weight terms with support on the designated loop
    def star(x,q):
        for k,w in T.items():
            if sum(k)!=2*q or not all(k[j]>0 for j in K[x]):continue
            r=[v-(j in K[x]) for j,v in enumerate(k)]
            yield place(x,r),w
    # restrict extra single stars to the connected neighborhood of this realization
    sums=Counter();events=Counter()
    for up in [None]+(list(K) if len(K)==3 else []):
        cost=len(K)+(up is not None)
        for picks in product(*(star(x,1+(x==up)) for x in K)):
            D={};factor=F(4)
            for pairs,w in picks:D.update(pairs);factor*=w
            W=check(D,c)
            sums['local'+str(cost)]+=factor*W;events['local'+str(cost)]+=1
            if cost==4:continue
            sites=set(c)|{u for e in D for u in e}
            roots=sites|{shift(v,i,-1) for v in sites for i in I}
            for x in sorted(roots):
                for i,j in combinations(I,2):
                    extra=place(x,[int(a in (i,j)) for a in I])
                    if x not in sites and all(y not in sites for _,y in extra):continue
                    # At a root already present only the normalization is subtracted.
                    U=0 if x in K else check({**D,**extra},c)
                    sums['attach']+=factor*A*U
                    sums['subtract']-=factor*A*W*12
                    events['attach']+=int(x not in K);events['subtract']+=1
    r=sums['local3'];s=sums['local4']+sums['attach']+sums['subtract']
    print('  q4/A^4 upgrade,attach,normalization',*(sums[k]/A**4 for k in ('local4','attach','subtract')))
    print('  events',*sorted(events.items()))
    return r,s
def test(name,*a,goal=z3.unsat):
    s=z3.Solver();s.add(*a);r=s.check();assert r==goal
    print(name,r)
if __name__=='__main__':
    a,b,h=z3.Ints('a b h')
    test('odd Fourier index',2*a==2*b+1)
    test('two square lifts',a>=2,b>=2,h>=1,a+b+h<=4)
    test('first charge-two index',2*a==2,a>0,goal=z3.sat)
    for n in (4,6,8):
        allC=list(cycles(n))
        print('size',n,'all unoriented per site',len(allC),'active roots',sorted(Counter(len(edges(c)) for c in allC).items()))
        short=Counter(orbit(c) for c in allC if len(edges(c))<=4)
        for c,k in sorted(short.items()):
            print(word(c),'multiplicity',k,'roots',len(edges(c)))
            a,b=score(c)
            if n==4:assert a==144*A**3
            print('  q3 q4',a,b,'scaled',a/A**3,b/A**4)
