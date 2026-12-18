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
A=S.zeros(5)
for i in range(1,5):A[0,i]=A[i,0]=1
H=-A
P=S.diag(0,1,-1,0,0);C=S.zeros(5);C[1,2]=C[2,1]=1
# h=1 here, tensor identity on the spinor modes. Spectral projectors by interpolation.
R=[(H**2-2*H)/8,S.eye(5)-H**2/4,(H**2+2*H)/8]
assert sum(R,S.zeros(5))==S.eye(5)
for v,r in zip([-2,0,2],R):
    assert r*r==r and H*r==v*r
    print('energy/h',v,'rank per spin',r.trace())
for name,O in [('plus',P),('cross',C)]:
    weights=[(R[0]*O*r*O).trace() for r in R]
    assert all(w>=0 for w in weights)
    assert sum(weights)==(R[0]*O**2).trace()
    print(name,'mean',(R[0]*O).trace(),'weights gap/h 0,2,4',weights)
