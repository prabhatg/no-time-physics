"""Coordinates doubled. The old sites have even coordinates and sum 2 mod 4."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
import z3

def check(name,want,*terms):
    s=z3.Solver()
    s.add(*terms)
    assert s.check()==want
    print(name,want)
x,y,z,w,h,k=z3.Ints('x y z w h k')
old=(x+y+z+w)%2==1
check('axis old counterexample at integer',z3.unsat,old,(x+y+z+2*h-w)%2!=1)
check('axis half-step old survivor',z3.unsat,old,(x+y+z+1-w)%2==1)
check('axis quarter-step integral image',z3.unsat,2*k==1-2*w)
check('diagonal old counterexample',z3.unsat,old,(-w+y+z-x)%2!=1)
check('involutive half-period shift N six',z3.sat,k==3,2*k%6==0,(k+1)%2==0)
check('involutive odd shift N multiple four',z3.unsat,k%2==1,2*k==4*h)

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def isold(p):return all(x%2==0 for x in p) and sum(p)%4==2
def side(d):return (d>0)-(d<0)
def profiles():
    unit=[r for r in product(range(-2,3),repeat=4) if dot(r,r)==4]
    for p in product(range(4),repeat=4):
        if any((x-p[0])%2 for x in p) or isold(p):continue
        rays=[r for r in unit if isold(add(p,r))]
        pairs=[(r,tuple(-x for x in r)) for r in rays if r>tuple(-x for x in r)]
        assert len(rays)==8 and len(pairs)==4
        for facet in product(*pairs):
            assert all(dot(a,b)==0 for a,b in combinations(facet,2))
            yield (p,)+tuple(add(p,r) for r in facet)
cells=list(profiles())
assert len(cells)==384
for name,n,q in [('site',(0,0,0,1),0),('half',(0,0,0,1),1),
                 ('quarter',(0,0,0,1),F(1,2)),('diagonal',(1,0,0,1),0)]:
    hist=Counter()
    splits=Counter()
    root=Counter()
    sign_examples=Counter()
    for cell in cells:
        for offset in (-8,-4,0,4,8):
            s=[side(dot(n,p)+offset-q) for p in cell]
            if min(s)>0 or max(s)<0:continue
            hist[tuple(s.count(i) for i in (-1,0,1))]+=1
            if min(s)*max(s)!=-1:continue
            splits[s[0],s[1:].count(-1),s[1:].count(0),s[1:].count(1)]+=1
            for i in range(5):
                other=[a for a in range(5) if a!=i]
                for chord in [()]+list(combinations(other,2)):
                    f=[j for j in other if j not in chord]
                    # The f product has one odd component per endpoint.
                    factors=[r for j in f for r in (s[i],s[j])]
                    kind='V' if not chord else 'R'
                    root[kind,s[i],tuple(factors.count(t) for t in (-1,0,1))]+=1
                    inv=sum(a>b for u,a in enumerate(factors) for b in factors[u+1:])
                    # Flipping a strict ray reverses its two odd factors and the f sign.
                    # Equal-side exchanges are internal to that side's polynomial.
                    if s[i]!=s[f[0]]:
                        rev=factors.copy()
                        rev[0],rev[1]=rev[1],rev[0]
                        inv2=sum(a>b for u,a in enumerate(rev) for b in rev[u+1:])
                        assert (inv-inv2)%2==1
                        sign_examples[kind,(-1)**inv]+=1
    print(name,'touching plane (-,0,+)',sorted(hist.items()))
    print('strict crossings (center side; tip counts)',sorted(splits.items()))
    if name=='site':assert not splits
    if name=='diagonal':assert set(splits)=={(0,1,2,1)}
    for kind in ('R','V'):
        assert sum(v for (k,*_),v in root.items() if k==kind)==sum(splits.values())*(30 if kind=='R' else 5)
    print('sampled reverse signs',sorted(sign_examples.items()))
    if name=='diagonal':
        print('straddling terms (kind, root side, fermion counts)',sorted(root.items()))
for m in [F(1),F(3,2),F(-2)]:
    h1,h2=4/m,12/m**2
    assert h2-h1*h1==-4/m**2
    print('bare mass',m,'moments',h1,h2,'det',h2-h1*h1)
# Fixed site's saturated mass functional: B^r with r from zero to four.
# The product is commutative since each Grassmann bilinear is even.
import math
import sympy as sy
M=sy.Symbol('m',real=True)
def bare(r):return 0 if r>4 else sy.diff(M**4,M,r)
gram=sy.Matrix(5,5,lambda i,j:bare(int(i+j)))
assert gram.det()==24**5
assert gram.subs(M,0)==24*sy.eye(5)[:,::-1]
assert gram[:2,:2].det()==-4*M**6
print('mass moment determinant',gram.det(),'zero-mass antidiagonal 24')
