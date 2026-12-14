"""Agent B independent checks for LAW-0154 (row 1486, CICY 5452).
(1) Charge graph: supports with both rank-three textures, required types, exits from block {1,3,4}.
(2) Koszul sufficient-condition vanishings on Y=V(P1,P2,P4) and X=V(P1..P4) in P1^4 x P3, cover level."""
import itertools,sys
from math import comb
exec(open('../pr338/screen_b.py').read().split('def main')[0])
T=('2','3','3');F=('24','35','45');H=('25',)
S=('13','15','25','31','34','35','41','42','52','54')
sup=[]
for k in range(len(S)+1):
    for sub in itertools.combinations(S,k):
        up=[[feasible(sub,vec((x,y),(H[0],))) for y in T] for x in T]
        dn=[[feasible(sub,vec((x,y,H[0]))) for y in F] for x in T]
        if mrank(up)==3 and mrank(dn)==3: sup.append(sub)
print('supports with both ranks',len(sup),'minimum size',min(map(len,sup)),'count at min',sum(len(s)==min(map(len,sup)) for s in sup))
req=set(S)
for s in sup: req&=set(s)
print('types in every support',sorted(req))
print('arrows leaving block 134 (unit moves j->i, j in 134, i in 25):',[s for s in S if s[1] in '134' and s[0] in '25'])
print('replacement L24 -> Hd25 charge needs dressing; S54 alone feasible:',feasible(('54',),vec(('24',),('25',))))
# (2) Koszul
L={1:(1,0,1,1,-1),2:(1,0,-2,0,0),3:(0,1,1,-2,0),4:(-1,0,0,1,0),5:(-1,-1,0,0,1)}
Q=[(1,0,2,0,1),(1,0,0,0,1),(0,1,0,2,1),(0,1,0,0,1)]
dims=(1,1,1,1,3)
def bott(n,d):  # (degree, dim)
    if d>=0: return {0:comb(n+d,n)}
    if d<=-n-1: return {n:comb(-d-1,n)}
    return {}
def amb(D):
    h={}
    for parts in itertools.product(*[list(bott(n,d).items()) for n,d in zip(dims,D)]):
        q=sum(p[0] for p in parts);m=1
        for p in parts:m*=p[1]
        h[q]=h.get(q,0)+m
    return h
def koszul_terms(D,eqs,q):
    """all ambient groups H^{q+k}(A, D - sum of k equations) feeding H^q(Z,D)"""
    out=[]
    for k in range(len(eqs)+1):
        for sub in itertools.combinations(eqs,k):
            E=tuple(D[i]-sum(e[i] for e in sub) for i in range(5))
            v=amb(E).get(q+k,0)
            if v: out.append((k,E,v))
    return out
def add(*a): return tuple(map(sum,zip(*a)))
def neg(a): return tuple(-x for x in a)
Yeq=[Q[0],Q[1],Q[3]]
O=(0,)*5
detB=add(L[2],L[5])
print('Y: H^2(det B0) feeders',koszul_terms(detB,Yeq,2))
for name,D in [('O',O),('L2-L5',add(L[2],neg(L[5]))),('L5-L2',add(L[5],neg(L[2])))]:
    print('Y: H^2(End B0 part',name,') feeders',koszul_terms(D,Yeq,2))
for name,D in [('L2(-Q3)',add(L[2],neg(Q[2]))),('L5(-Q3)',add(L[5],neg(Q[2])))]:
    print('Y: kernel',name,'feeders for q=0..4',[koszul_terms(D,Yeq,q) for q in range(5)])
