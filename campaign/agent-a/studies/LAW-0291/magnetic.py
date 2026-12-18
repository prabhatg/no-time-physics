"""Coefficient per longitudinal cell in the infinite alternating string.
Enumerate directed moves meeting the string, then all overlapping moves."""
from stencil import stencil
from itertools import combinations
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
import sympy as S
def edge(e):
    x,y,c=e
    return (tuple(b-a for a,b in zip(x,y)),c,*x)
def move(w,o):
    a,b,c=o
    return {(r,t,x+a,y+b,z+c):v for (r,t,x,y,z),v in w.items()}
def offsets(w,u):
    return sorted({(x-X,y-Y,z-Z) for r,t,x,y,z in w for R,T,X,Y,Z in u if r==R and t==T})
def hits(w,m):return any(e in m for e in w)
def make(i,j,c):
    return {edge(e):v for e,v in stencil(i,j,c==2,c%2).items()}
moves=[make(i,j,c) for i,j in combinations(range(3),2) for c in range(3)]
keys=sorted({e[:2] for w in moves for e in w})
A=S.zeros(len(keys),9)
for i,w in enumerate(moves):
    for (r,t,x,y,z),v in w.items():
        A[keys.index((r,t)),i]+=v*S.Rational(2)**x*S.Rational(3)**y*S.Rational(5)**z
print('Laurent rank',A.rank())
assert A.rank()==9
def string():
    m=Counter()
    for i in range(-9,10):
        for e,v in move(moves[0],(i,0,0)).items():m[e]+=(-1 if i%2 else 1)*v
    return {k:v for k,v in m.items() if v}
def cost(w,m):
    d=0
    for e,v in w.items():
        a=m.get(e,0)
        if abs(a+2*v)>4:return 0
        d+=2*v*(v+a)
    assert d>0
    return d
@lru_cache(None)
def term(a,b,c,same):
    # coefficient for ordered pair i,j. Zero cost encodes forbidden or return.
    x=Q(1,a) if a else Q(0)
    y=Q(1,b) if b else Q(0)
    return x*x*y-((x*x if same else (x+y)**2/2)/c if c else 0)
def combo(w,u,m):
    v=w.copy()
    for e,a in u.items():v[e]=v.get(e,0)+a
    if not any(v.values()):return 0
    return cost(v,m)
def coeff(stencils,m,cell=False):
    c2=c4=Q(0)
    stats=Counter()
    for i,w0 in enumerate(stencils):
        origins=sorted({(0,d[1],d[2]) for d in offsets(m,w0)}) if cell else [(0,0,0)]
        for o in origins:
            W=move(w0,o)
            if cell and len(stencils)==2 and o[1:]!=(0,0):continue
            if not hits(W,m):continue
            for sign in [-1,1]:
                w={e:sign*a for e,a in W.items()}
                a,A=cost(w,m),cost(w,{})
                c2+=Q(1,A)-(Q(1,a) if a else 0)
                for u0 in stencils:
                    for off in offsets(w,u0) if cell else [(0,0,0)]:
                        U=move(u0,off)
                        if cell and len(stencils)==2 and off[1:]!=(0,0):continue
                        if not hits(U,w):continue
                        both=hits(U,m)
                        for t in [-1,1]:
                            u={e:t*v for e,v in U.items()}
                            b,B=cost(u,m),cost(u,{})
                            c,C=combo(w,u,m),combo(w,u,{})
                            same=w==u
                            val=term(a,b,c,same)-term(A,B,C,same)
                            # If only first hits the string, include reverse order too.
                            if not both:val+=term(b,a,c,same)-term(B,A,C,same)
                            c4+=val
                            stats[i]+=val
    return c2,c4,stats
if __name__=='__main__':
    for count in [2,9]:
        a,b,pieces=coeff(moves[:count],string(),True)
        assert a==(-Q(37,240) if count==2 else -Q(2957,18480))
        print('moves',count,'second',a,'fourth',b,'%.10f'%b)
        print('by first overlap',sorted(pieces.items()))
        for r in (Q(1,10),Q(1,2),Q(1),Q(2),Q(3)):
            print(r,'series only %.8f'%(2+r*r*a+r**4*b))
