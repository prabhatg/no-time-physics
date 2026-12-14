"""Roots in twice-Cartesian units. Sl2 coroots are ei+ej and ei-ej."""
from itertools import combinations,product
from collections import Counter
roots=[tuple(s if n==i else t if n==j else 0 for n in range(8)) for i,j in combinations(range(8),2) for s,t in product([-2,2],repeat=2)]
roots.extend(q for q in product([-1,1],repeat=8) if sum(x<0 for x in q)%2==0)
assert len(set(roots))==240
W=Counter(tuple((q[2*i]+t*q[2*i+1])//2 for i in range(4) for t in [1,-1]) for q in roots)
assert len(W)==240
A=Counter()
for q in W:
 if max(map(abs,q))==2:
  assert sum(map(abs,q))==2
  continue
 a=tuple(j+1 for j,x in enumerate(q) if x)
 assert len(a)==4
 A[a]+=1
assert len(A)==14 and set(A.values())=={16}
print('eight adjoints and fourteen fourfold tensors')
count=Counter()
for a in sorted(A):
 tag=''.join(str(j) for j in a if j<=5)
 m=2**(4-len(tag))
 print(a,tag,'multiplicity',m)
 count[tag]+=m
assert count['5']==8 and count['1234']==1
for i,j in combinations('1234',2):
 assert count[i+j]==4 and count[i+j+'5']==2
