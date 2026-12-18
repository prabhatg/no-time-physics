# First block adapted from LAW-0286/hopping.py, Clifford arithmetic with exact Gaussian integers.
from itertools import product,permutations
from collections import Counter
import numpy as np
import sympy as S
I=np.eye(2,dtype=complex)
Z=np.zeros_like(I)
B=[I,np.array([[0,1j],[1j,0]]),np.array([[0,1],[-1,0]]),np.diag([1j,-1j])]
G=[np.block([[Z,q],[q.conj().T,Z]]) for q in B]
for a,g in enumerate(G):
    for b,k in enumerate(G):assert np.array_equal(g@k+k@g,2*int(a==b)*np.eye(4))
def sign(t):return (-1)**sum(u>v for i,u in enumerate(t) for v in t[i+1:])
def entries(i,g):
    for a,b in zip(*g.nonzero()):
        yield int(a),4*i+int(b),g[a,b]
        yield 4*i+int(b),int(a),-g[a,b].conjugate()
V=Counter()
for p in permutations(range(4)):
    for terms in product(*(entries(i+1,G[j]) for i,j in enumerate(p))):
        row,col,vals=zip(*terms)
        if len(set(row))!=4 or len(set(col))!=4:continue
        x=sign(p)*sign(row)*sign(col)
        for a in vals:x*=a
        V[tuple(sorted(row)),tuple(sorted(col))]+=x
V={k:v for k,v in V.items() if v}
assert V and all(V[b,a]==v.conjugate() for (a,b),v in V.items())
assert all(float(v.real).is_integer() and float(v.imag).is_integer() for v in V.values())
print('four-particle 120V nonzeros',len(V),'Frobenius square',sum(int((v*v.conjugate()).real) for v in V.values()))
# Rectangle horizontal direction x. Center is the midpoint on the lower rail.
from collections import defaultdict
from math import comb
W=Counter()
for i in [-1,0]:
    a,b,c,d=(i,0),(i+1,0),(i+1,1),(i,1)
    for u,v,t in [(a,b,1),(b,c,1),(c,d,1),(d,a,1),(a,c,-1),(b,d,-1)]:
        W[tuple(sorted([u,v]))]+=t
force,inc=Counter(),Counter()
for (x,y),m in W.items():
    for u,v in [(x,y),(y,x)]:
        inc[u]+=m
        for j in range(2):force[u,j]+=(v[j]-u[j])*m
assert not any(force.values())
sites=[(0,0),(-1,0),(-1,1),(1,0),(1,1)]
odd={x for x in inc if inc[x]%2}
assert odd==set(sites[1:])
for (row,col),v in V.items():
    toggles=Counter(sites[j//4] for j in row+col)
    assert {x for x,n in toggles.items() if n%2}==odd
print('bare fourth-degree nonzero entries violating center',len(V))
print('dressed force and center defects',0,0,'max shift',max(W.values()),'norm2',sum(t*t for t in W.values()))
for N in range(5):
    print('sector',N,'dimension',comb(20,N),'bare V entries',len(V) if N==4 else 0)
# Profiled information for a shared unknown log-gain and log-ratio
X=S.Matrix([[1,0],[1,1]])
Q=X.T*X
print('information per independent log-pair, variance 1',Q,'profile',Q[1,1]-Q[1,0]**2/Q[0,0])
