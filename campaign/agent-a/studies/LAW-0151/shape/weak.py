"""Independent cut test for arbitrary numbers of neutral EW doublet pairs."""
from itertools import product
def vec(*idx):
    return tuple(idx.count(i)-idx.count(-i) for i in range(1,6))
def add(*vecs):
    return tuple(map(sum,zip(*vecs)))
def neg(v):return tuple(-i for i in v)
def C1(v):return v[0]
def C3(v):return v[2]
def C13(v):return v[0]+v[2]

S=[vec(a,-b) for a,b in [(2,1),(4,2),(5,2),(4,3),(5,3),(4,5),(5,4)]]
H=[vec(3,i) for i in (4,5)]
U=list(map(neg,H))
F=[vec(1,2),vec(4,5)]
T=[vec(i) for i in (3,4,5)]
A=[add(u,d) for u,d in product(U,H)]
B=[add(u,d) for u,d in product(U,H+F)]
assert all(C3(v)<=0 and C13(v)<=0 for v in S+B)
assert all(C1(v)<=0 for v in S+A)
assert all(C1(v)==C3(v)==0 for v in A)
for t,v,u in product(T[1:],T[1:],U):
    q=add(t,v,u)
    assert sum(q)==0 and C3(q)<0
for t,h in product(T,H):
    q=add(t,F[1],h)
    assert sum(q)==5 and C1(q)<1
for t,d in product(T[1:],H+F):
    q=add(t,F[1],d)
    assert sum(q)==5 and C13(q)<2
assert add(T[0],F[1],F[0])==add(T[1],F[0],H[1])==(1,)*5
assert add(T[0],T[1],U[0])==(0,)*5
assert add(H[0],U[1],S[-1])==add(H[1],U[0],S[-2])==(0,)*5
print('VERIFIED arbitrary Higgs doublet insertions, up rank <=2, down <=1')
print('VERIFIED arbitrary Higgs and lepton doublet insertions, up rank <=2, down <=2')
print('VERIFIED H34 Hbar35 uses S54 and H35 Hbar34 uses S45')
