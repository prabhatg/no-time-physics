import itertools as it,math as m
from collections import Counter
L=[(1,0,1,1,-1),(1,0,-2,0,0),(0,1,1,-2,0),(-1,0,0,1,0),(-1,-1,0,0,1)]
Q=[(1,0,2,0,1),(1,0,0,0,1),(0,1,0,2,1),(0,1,0,0,1)]
X=[(1,0)]*4+[(1,1,0,0)]
def add(*v):return tuple(map(sum,zip(*v)))
def neg(v):return tuple(-x for x in v)
def words(w):
 if w[0]=='s':return add(L[int(w[1])-1],neg(L[int(w[2])-1]))
 if w[0]=='-':return neg(words(w[1:]))
 return add(*(L[int(c)-1] for c in w))
def parity(k,X):
 if k<0:
  if k>-len(X):return Counter()
  return Counter({(p+sum(X))%2:v for p,v in parity(-k-len(X),X).items()})
 return Counter(sum(a)%2 for a in it.combinations_with_replacement(X,k))
def e1(v):
 out={}
 for r in range(5):
  for I in it.combinations(range(4),r):
   d=add(v,*(neg(Q[i]) for i in I))
   q=sum(len(t)-1 for t,k in zip(X,d) if k<0)
   pts=[parity(k,t) for k,t in zip(d,X)]
   a=Counter()
   for par in it.product(*(w.items() for w in pts)):
    a[(sum(v for v,n in par)+sum(i%2==0 for i in I))%2]+=m.prod(n for v,n in par)
   if a:out[(''.join(str(i+1) for i in I),q-r)]=(a[0],a[1])
 return out
# Characters are bits for the coefficient of (-1). The singleton S54 is odd upstairs.
def powgroup(d,X):
 if d<0:
  if d<=-len(X):
   for a in powgroup(-len(X)-d,X):yield tuple(-1-j for j in a)
 else:
  for a in it.combinations_with_replacement(range(len(X)),d):
   yield tuple(a.count(i) for i in range(len(X)))
def projected(w,js,h):
 d=add(words(w),*(neg(Q[int(i)-1]) for i in js))
 out=[]
 for u in it.product(*(powgroup(k,t) for k,t in zip(d,X))):
  e=sum(u,())
  if (sum(i*j for i,j in zip(e,sum(X,())))+sum(i in '13' for i in js))%2==h:out.append(e)
 assert len(out)==e1(words(w))[js,1][h]
 return sorted(out)
for label in ['s41','s54','s15','3','s13','24','35','1','15','-25']:
 print(label,sorted(e1(words(label)).items()))
def res(*w):
 return int(add(*w)==(-1,)*12)
a=projected('s41','1',0)
b,=projected('s54','3',1)
d=projected('s15','24',1)
M=[[res(x,b,y) for x in a] for y in d]
print('S41 basis',a,'S54',b,'S15 basis',d)
print('F15 rows by S41 columns, S54 stripped, common trace sign suppressed',M)
assert sorted(M)==[[0,0],[0,0],[0,1],[1,0]]
hu,=projected('-25','124',0)
lepton,=projected('24','',1)
wrong,=projected('24','',0)
print('replacement, swapped character',res(b,lepton,hu),res(b,wrong,hu))
assert res(b,lepton,hu)==1 and res(b,wrong,hu)==0
# Require 41 and 54 on every holomorphic word, allowing arbitrary singlet degree.
import z3
allS='13 15 25 31 34 35 41 42 52 54'.split()
def test(arrows,net,minimum):
 z={k:z3.Int('m'+k) for k in arrows}
 s=z3.Solver()
 s.add(*(u>=0 for u in z.values()))
 for k in '12345':
  s.add(sum((int(i==k)-int(j==k))*z[i+j] for i,j in arrows)==net[int(k)-1])
 assert s.check()==z3.sat
 s.push()
 s.add(z3.Or(z['41']<minimum,z['54']<minimum))
 assert s.check()==z3.unsat
 s.pop()
 s.add(z['41']==minimum,z['54']==minimum)
 assert s.check()==z3.sat
for A in ['13 15 25 41 42 54'.split(),allS]:
 for v,n in [((-1,0,0,0,1),1),((0,0,-1,0,1),1),((0,1,-2,0,1),2)]:
  test(A,v,n)
  print(len(A),'arrows, charge',v,'minimum on each of 41 and 54:',n,'lower violation UNSAT, joint equality SAT')
# Rival permitting a new 51 invalidates the F15 factorization.
assert '51' not in allS
