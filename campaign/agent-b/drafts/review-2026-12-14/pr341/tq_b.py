"""Agent B independent checks for LAW-0155 (tetraquadric, cover level, own code)."""
import itertools
from fractions import Fraction as Fr
from math import comb
L={1:(-1,0,0,1),2:(-1,-3,2,2),3:(0,1,-1,0),4:(1,1,0,-2),5:(1,1,-1,-1)}
add=lambda *v:tuple(map(sum,zip(*v)))
def p1(d): return {0:d+1} if d>=0 else ({1:-d-1} if d<=-2 else {})
def amb(D):
    h={}
    for parts in itertools.product(*[list(p1(d).items()) for d in D]):
        q=sum(p[0] for p in parts);m=1
        for p in parts:m*=p[1]
        h[q]=h.get(q,0)+m
    return h
# 1. the four graded pieces of B' (x) L3 are empty on both Koszul pages
for i in (1,2,4,5):
    D=add(L[i],L[3]);print(f'L{i}+L3 = {D}: ambient {amb(D)} twisted {amb(tuple(d-2 for d in D))}')
# 2. topology on the cover: d_rst = 2 for distinct r,s,t; c2(TX)=(24,24,24,24)
def d(r,s,t): return 2 if len({r,s,t})==3 else 0
c2=[Fr(0)]*4
for r in range(4):
    c2[r]=-Fr(1,2)*sum(d(r,s,t)*L[a][s]*L[a][t] for a in L for s in range(4) for t in range(4))
print('c1 =',add(*L.values()),' c2(V) =',[int(x) for x in c2],' c2(TX)-c2(V) =',[24-int(x) for x in c2])
def chi(k): return sum(Fr(d(r,s,t)*k[r]*k[s]*k[t],6) for r in range(4) for s in range(4) for t in range(4))+Fr(1,12)*sum(24*x for x in k)
chiV=sum(chi(L[a]) for a in L)
chiW=sum(chi(add(L[a],L[b])) for a,b in itertools.combinations(L,2))
print('chi(V) =',chiV,' chi(wedge2 V) =',chiW,' index on Z2xZ2 quotient =',chiV/4)
# 3. slopes at J=(7,6,8,21/4): mu(L) = d_rst k^r J^s J^t
J=(Fr(7),Fr(6),Fr(8),Fr(21,4))
mu=lambda k: sum(d(r,s,t)*k[r]*J[s]*J[t] for r in range(4) for s in range(4) for t in range(4))
print('slopes at t=0:',{a:mu(L[a]) for a in L},' mu(U = L1+L2+L3+L4 lines) =',sum(mu(L[a]) for a in (1,2,3,4)))
