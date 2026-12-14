"""Strict locus over characteristic zero and cubic control over Q(theta)."""
import sympy as s
import z3
from ambient import basis, char
from collections import defaultdict
from itertools import product
B=basis(False)
# Each entry below is a coefficient of a_i a_j in the raw square.
raw=[list(map(int,line.split())) for line in open('products.dat')]
mat=s.SparseMatrix(len(raw),676,{(r,j):t for r,v in enumerate(raw) for j,t in zip(v[::2],v[1::2])})
from collections import Counter
red,piv=mat.rref()
counts=Counter(i for i,j in red.todok())
forbidden={divmod(j,26) for i,j in enumerate(piv) if counts[i]==1}
active={i for i in range(26) if (i,i) not in forbidden}
X={1,2,3,4,5}
Y={7,8,9,10,11}
F={12,13,16,17}
G={18,19,22,23}
assert active==X|Y|F|G
assert all((i,j) in forbidden for i,j in product(F,G))
print('VERIFIED square rows',len(raw),'rational rank',len(piv),'isolated forbidden products',len(forbidden))
print('VERIFIED possible strict indices',sorted(active))
# No reduction to a real variety. Use only necessary zero-product constraints.
b=[z3.Bool('b%d'%i) for i in range(26)]
def used(st):return z3.Or([b[i] for i in sorted(st)])
def query(title,formula,expect):
 solver=z3.Solver()
 solver.add(*(z3.Not(z3.And(b[i],b[j])) for i,j in sorted(forbidden)),formula)
 assert solver.check()==expect
 print('VERIFIED Z3',title,expect)
query('both transfer orientations',z3.And(used(F),used(G)),z3.unsat)
for st in F,G:
 assert not any(divmod(j,26)[0] in st and divmod(j,26)[1] in st for i,j in mat.todok())
 query('pure four amplitudes '+str(sorted(st)),z3.And(*[b[i] for i in st]),z3.sat)
# Check the endpoints of every allowed neutral insertion.
with open('basis.txt') as f:
 assert tuple(map(int,f.readline().split()))==(26,342)
 for i in range(26):
  T=[list(map(int,f.readline().split())) for _ in range(int(f.readline()))]
  if i not in active:continue
  if i in X|F:src={0,2,3,4,5,10}
  else:src={1,6,7,8,9,11}
  if i in X:dest={10}
  if i in Y:dest={11}
  if i in F:dest={1,6,7,8,9,11,12}
  if i in G:dest={0,2,3,4,5,10,12}
  assert all(t[0] in src and t[1] in dest for t in T)
  if i in X|Y:assert all(t[0] not in dest for t in T)
a=s.symbols('a0:26')
D=s.zeros(22,64)
for line in open('cross.dat'):
 i,j,u,v,w=map(int,line.split())
 assert j==-1 # No quadratic perturbations even before restricting to strict solutions
 D[u,v]+=w*(a[i] if i>=0 else 1)
 assert char(B[1][v])==char(B[2][u])
indices=(2,6,9,11,12,16,19,21)
assert D.extract(indices,range(8)).det()==1
assert not any(D.extract(indices,range(8,64)))
out=D.todok()
out={key:v for key,v in out.items() if key[1]>=8}
assert out=={(1,16):a[12],(1,22):a[13],(20,16):a[17],(17,14):a[16],(18,13):-a[16],
             (0,36):a[18],(0,42):a[19],(10,36):a[22],(7,34):a[23],(8,33):-a[23]}
print('VERIFIED 40 cross terms x 64 columns zero, unit minor 1')
for (i,j),w in sorted(out.items()):print('character,row,col,value',char(B[1][j]),i,j,w)
# Replace each field coefficient by rational multiplication on (1,theta,theta^2).
# This regular representation multiplies every field rank by three.
def regular(a,b,c):return s.Matrix([[a,2*c,2*b],[b,a,2*c],[c,b,a]])
T=defaultdict(dict)
for line in open('stream.dat'):
 m,d,n,i,j,q,r,w=map(int,line.split())
 assert char(B[d][j])==char(B[d+1][i])
 T[m,d,n][i,j]=regular(q,r,w)/12**n
def block(m,d,n,k):
 C=[j for j,v in enumerate(B[d]) if char(v)==k]
 R=[i for i,v in enumerate(B[d+1]) if char(v)==k]
 M=s.zeros(3*len(R),3*len(C))
 for (i,j),w in T[m,d,n].items():
  if j not in C:continue
  u,t=3*R.index(i),3*C.index(j)
  M[u:u+3,t:t+3]=w
 return M
for mode in (0,1):
 for k in (0,2,1):
  P=[block(mode,0,n,k) for n in range(4)]
  D=[block(mode,1,n,k) for n in range(4)]
  for n in range(4):assert not any(sum((D[i]*P[n-i] for i in range(n+1)),s.zeros(D[0].rows,P[0].cols)))
  # Full block rank, no prior choices of representatives or pivot basis.
  assert P[0].to_DM().rank()==(39 if k==0 else 30)
  u,v=D[0].shape
  A=s.zeros(4*u,4*v)
  for i in range(4):
   for j in range(i+1):A[u*i:u*(i+1),v*j:v*(j+1)]=D[i-j]
  rows=[A[:n*u,:n*v].to_DM().rank() for n in range(1,5)]
  assert all(w%3==0 for w in rows)
  rows=[w//3 for w in rows]
  expected=[2,6,10,14] if k else ([4,9,16,24] if mode else [4,9,15,21])
  assert rows==expected
  pairs=(6 if k==0 else 4)-(rows[-1]-rows[-2]-rows[0])
  print('VERIFIED mode,character,blocks,pairs',mode,k,rows,pairs)
  if not k:
   for n in range(4):
    t={i:sum((T[mode,1,n-r].get((i,j),s.zeros(3)) for r,j in enumerate((52,1)) if r<=n),s.zeros(3)) for i in range(22)}
    assert {i:w for i,w in t.items() if any(w)}==({10:regular(0,3,0)} if mode and n==3 else {})
   # Verify the new output itself is nonzero modulo earlier images.
   E=s.zeros(4*u,3)
   C=[i for i,v in enumerate(B[2]) if char(v)==0]
   i=3*u+3*C.index(10)
   E[i:i+3,:]=s.eye(3)
   assert A[:,:].row_join(E).to_DM().rank()==3*(rows[-1]+1-mode)
   assert A[:,v:].row_join(E).to_DM().rank()==3*(rows[-2]+1)
   print('VERIFIED column e52 + t e1 in L. Third coefficient in row 10 =', '3 theta' if mode else '0')
