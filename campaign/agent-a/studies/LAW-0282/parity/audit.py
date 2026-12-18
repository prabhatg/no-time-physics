from itertools import product
from search import *
from fractions import Fraction as Fr
from math import factorial
import z3
import sympy as sp

# Directions 0,1 tagged on the + corner. A six-edge loop flips exactly
# one leg at the tagged site. All positions in all loops lie in [-1,1]^4.
def cycles():
    for a,c in product((0,1),(2,3)):
        for d in set(range(4))-{a,c}:
            yield (O, e[a], sub(e[a],e[d]),add(sub(e[a],e[d]),e[c]), sub(e[c],e[d]),e[c])
def mod(p,n):return tuple(k%n for k in p)
for N in [4,5,7]:
    common=None
    for path in cycles():
        x=tuple(mod(v,N) for v in path)
        links=set()
        for j in (0,2,4):
            for k in (j-1,j+1):
                assert mod(sub(x[k],x[j]),N) in e
                links.add((x[j],x[k]))
        assert len(links)==6
        assert sum((O,e[i]) in links for i in [0,1])==1
        degree=Counter((i,p) for v in links for i,p in enumerate(v))
        assert set(degree.values())=={2}
        common=set(degree) if common is None else common & set(degree)
    assert common=={(0,O)}
    print('N, shared nodes of 8 cycles',N,sorted(common))
# Z3 all locations, independently on the infinite cover, modulo injection as above.
def test(label,expected,*assumptions):
    s=z3.Solver();s.add(*assumptions)
    result=s.check()
    print(label,result)
    assert result==expected
a=z3.Int('sign');u=z3.Ints('u0 u1 u2 u3')
def fixed(p):return z3.And([l==m for l,m in zip(p,u)])
allhit=[z3.Or([z3.And(a==i%2,fixed(p)) for i,p in enumerate(path)]) for path in cycles()]
test('distinct signed node on every loop',z3.unsat,z3.Not(z3.And(a==0,fixed(O))),*allhit)
test('repeated node',z3.sat,a==0,fixed(O),*allhit)
# Curvature plus volume spans arbitrary edge signs.
cnt=z3.Int('cnt')
test('single unmatched link from V XOR R',z3.sat,cnt==4+5-2*4,cnt==1)

def starline(a,fa,b,fb):
    # same root, same triangle, common third f spoke
    shared=(a-fa)
    assert b-fb==shared and len(shared)==3 and len(fa&fb)==1
    root=next(iter(set.intersection(*(set(s) for s in fa|fb))))
    top={u for v in shared for u in v}-{root}
    common=next(iter(set(next(iter(fa&fb)))-{root}))
    others=sorted({u for v in fa|fb for u in v}-{root,common})
    def orientation(y):
        d=sp.Matrix([sub(t,root) for t in sorted(top)+[common,y]]).det()
        assert abs(d)==1
        return d
    assert orientation(others[0])*orientation(others[1])==-1
    return root,tuple(sorted(top)),common
def fverts(h):return {x for j in (1,3) for ed in h[j] for x in ed}

one=list(find([Q(O,0,1)]))
assert len(one)==18 and all(len(h[0])==len(h[2])==5 for h in one)
for h in one:starline(*h)
x,y,w=sp.symbols('x y w')
def coeff(poly,*gens):return int(sp.Poly(poly,*gens).coeff_monomial(sp.prod(gens)))
# Each of the three rays carries two insertions, selected by two derivatives.
moment=2**3*coeff((1+x+y+w)**4,x,y,w)
single=-Fr(moment*12*2,30**2)
print('one-point count, moment, individual and summed coefficient',len(one),moment,single,len(one)*single)
assert single==Fr(-128,25)

def contraction(deg):return Fr(factorial(4),factorial(4-deg))
for d in (0,2):
    qs=[Q(O,0,1),Q(e[d],0,1)]
    assert len(qs[0]^qs[1])==4
    h2=list(find(qs))
    h3=list(find3(qs))
    print('separation, two and three insertions',d,len(h2),len(h3))
    assert not h2 and not h3
    choices=[]
    for h,g in product(one,find([qs[1]])):
        if (h[0]|h[2])&(g[0]|g[2]):continue
        overlap=fverts(h)&fverts(g)
        if len(overlap)!=1:continue
        site=next(iter(overlap))
        if d==2 and site in (O,e[d]):continue
        ok,deg=compatible(qs,[h[1],h[3],g[1],g[3]])
        assert ok
        tags=(starline(*h),starline(*g))
        # Verify every sign-compatible proper partition of the six insertions
        # is either of the two separate single-source clusters.
        layer=(h[0],h[2],qs[0],g[0],g[2],qs[1])
        permitted=[]
        for mask in range(1,63):
            net=frozenset()
            for j,entry in enumerate(layer):
                if mask&(1<<j):net^=entry
            if not net:permitted.append(mask)
        assert permitted==[7,56]
        choices.append((tags,site))
    (h,g),site=min(choices)
    print('witness (root, triangle tips, common f leaf)',h,g,'shared site',site,'choices',len(choices))
    j=3 if site in (O,e[d]) else 1
    r=contraction(1+j)/(contraction(1)*contraction(j))
    print('ratio and connected tagged coefficient',r,(r-1)*single**2)
    assert r==Fr(1 if d==0 else 3,4)
