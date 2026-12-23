"""Agent B replay of LAW-0431 (#915). Own implementation of the uncolored fusion rule from fusion.md, with opaque random handles."""
import random, itertools, math
from math import comb, log2
from fractions import Fraction as F
random.seed(2431)
def grow(m,depth):
    new=lambda: random.getrandbits(64)
    parents={}; children={}
    root=new(); layer=[]
    for _ in range(m):
        c=new(); parents[c]=[root]; layer.append(c)
    children[root]=list(layer)
    sizes=[len(layer)]; links=0
    for d in range(2,depth+1):
        sib={x:set() for x in layer}            # x,y siblings if they share a parent
        for x in layer:
            for g in parents[x]:
                for y in children[g]:
                    if y!=x: sib[x].add(y)
        groups=set()
        for x in layer:
            for g in parents[x]:
                kids=set(children[g])
                for y in children[g]:
                    if y==x: continue
                    grp={x,y}|{z for z in sib[x]&sib[y] if z not in kids}
                    groups.add(frozenset(grp))
        nxt=[]
        for grp in groups:
            c=new(); parents[c]=list(grp); nxt.append(c); links+=len(grp)
            for p in grp: children.setdefault(p,[]).append(c)
        for x in layer:
            if len(parents[x])==1:
                c=new(); parents[c]=[x]; nxt.append(c); links+=1; children.setdefault(x,[]).append(c)
        layer=nxt; sizes.append(len(layer))
    return sizes,links,parents,layer
for m in (3,4,5):
    D=12 if m<5 else 9
    sizes,links,parents,last=grow(m,D)
    expect=[comb(n+m-1,m-1) for n in range(1,D+1)]
    explinks=sum(m*comb(n+m-2,m-1) for n in range(2,D+1))
    print(f"== 1. m={m}: layer sizes match the free commutative monoid N^{m} (C(n+m-1,m-1)): {sizes==expect}; links {links} vs {explinks}: {links==explinks}")
print("   links after initialization through depth 24 for m=4, N^4 count:",sum(4*comb(n+2,3) for n in range(2,25)),"(A: 70,196)")
# 2. Dimension series from the FCC (A3 root lattice) ball B4(R)=(10R^3+15R^2+11R+3)/3
B=lambda R:F(10*R**3+15*R**2+11*R+3,3)
print("== 2. doubling dimension log2(B(2R)/B(R)):",", ".join(f"R={R}: {log2(B(2*R)/B(R)):.6f}" for R in (16,64,256,1024)))
# 3. Lorentz test: comparable fraction of two random points in a product order of 4 chains vs a 4D Minkowski interval
prod=2*F(1,2**4)
def mm(d): return F(math.gamma(d+1)*math.gamma(d/2)/(2*math.gamma(3*d/2))).limit_denominator(10**6)  # relations/(N^2/2)
print("== 3. comparable fraction: product of four chains",prod,"; Minkowski 4D interval",mm(4))
