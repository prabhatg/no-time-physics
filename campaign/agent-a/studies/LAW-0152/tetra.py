"""Exact Z2 x Z2 projected Koszul calculation on (P1)^4 at the finite-light hit."""
from itertools import product,combinations,permutations
from functools import cache
from collections import Counter
import hashlib,sympy as s
L=[(1,0,-3,0),(1,-2,3,0),(0,0,1,-1),(0,0,1,-1),(-2,2,-2,2)]
add=lambda *v:tuple(map(sum,zip(*v)))
neg=lambda x:tuple(-i for i in x)
flip=lambda x:sum((x[i:i+2][::-1] for i in range(0,8,2)),())
def mono(d):
 return [(i,d-i) for i in (range(d+1) if d>=0 else range(d+1,0))]
def base(d):return [sum(v,()) for v in product(*map(mono,d))]
def eig(d,a,b):
 assert sum(d)%2==0
 sign=(-1)**(b+sum(i<0 for i in d))
 out=[]
 for m in base(d):
  if sum(m[1::2])%2!=a:continue
  n=flip(m)
  if m<n:out.append({m:1,n:sign})
  elif m==n and sign==1:out.append({m:1})
 return out
def equation(seed):
 eq={}
 for j,w in enumerate(eig((2,)*4,0,0)):
  v=int.from_bytes(hashlib.sha256(bytes([seed,j])).digest()[:2],'little')%41-20 or 1
  for m,c in w.items():eq[m]=c*v
 assert all(eq.get(tuple(x for k in bits for x in (2*k,2-2*k)),0) for bits in product(range(2),repeat=4))
 for roots in product((1,-1),repeat=4):
  for imaginary in [0,1]:
   assert sum(c*s.prod(r**a for r,a in zip(roots,m[1::2]))*(-1)**(imaginary*(sum(m[1::2])//2)) for m,c in eq.items())
 return eq
def combine(B,v):
 return {k:c*w for w,b in zip(v,B) if w for k,c in b.items()}
@cache
def cohom(d,a,b,seed):
 C={}
 for m in [0,1]:
  x=add(d,(-2*m,)*4);w=eig(x,a,b)
  if w:C[m]=(sum(i<0 for i in x)-m,w)
 ans=[0]*4;reps=[]
 if 0 in C and 1 in C and C[1][0]+1==C[0][0]:
  i,P=C[1];j,Q=C[0]
  A=s.Matrix([[sum(c*polys[seed].get(add(k,neg(m)),0) for m,c in w.items()) for w in P] for k in map(min,Q)])
  rank=A.to_DM().rank()
  ans[i]=len(P)-rank;ans[j]=len(Q)-rank
  assert rank==min(len(P),len(Q)),(d,a,b,rank,A.shape)
  if i==1 and ans[i]:
   N=A.to_DM().nullspace().to_Matrix()
   assert N.rows==ans[i] and not any(A*N.T)
   reps=[(1,combine(P,list(N.row(k)))) for k in range(N.rows)]
  assert j!=1 or not ans[j]
 else:
  for m,(i,B) in C.items():
   ans[i]+=len(B)
   if i==1:reps.extend((m,w) for w in B)
 assert len(reps)==ans[1]
 return tuple(ans),reps
def triple(A,B,C):
 if not A or not B or not C:return {}
 assert len({m for m,v in A+B+C})<=2
 k=A[0][0]+B[0][0]+C[0][0]
 if k==0:return {}
 assert k==1
 out={}
 for i,(_,u) in enumerate(A):
  for j,(_,v) in enumerate(B):
   for l,(_,w) in enumerate(C):
    r=sum(a*b*w.get(add((-1,)*8,neg(x),neg(y)),0) for x,a in u.items() for y,b in v.items())
    if r:out[i,j,l]=r
 return out
fields={'T'+str(i+1):l for i,l in enumerate(L)}
fields.update({'F'+str(i+1)+str(j+1):add(L[i],L[j]) for i,j in combinations(range(5),2)})
fields.update({'S'+str(i+1)+str(j+1):add(L[i],neg(L[j])) for i,j in permutations(range(5),2)})
fields.update({'U'+h:neg(fields['F'+h]) for h in ('12','34')})
polys={i:equation(i) for i in [1,2]}
for seed in polys:
 D={}
 for n,d in fields.items():
  hw=[cohom(d,a,b,seed)[0] for a,b in product(range(2),repeat=2)]
  D[n]=hw
  if seed==1:print(n,hw)
 if seed==1:control=D
 assert D==control
 def B(n,b=0):return cohom(fields[n],0,b,seed)[1]
 assert {k:len(B(k)) for k in fields if B(k)}==dict(T1=1,T2=2,F15=3,S12=3,S21=1,S13=3,S14=3,S51=9,S23=3,S24=3,S25=12)
 assert {k:len(B(k,1)) for k in fields if B(k,1) and k[0]!='S'}==dict(T1=1,T2=2,F15=3,F12=1,F34=1,U12=1,U34=1)
 for i in ['T1','T2']:
  for j in ['T1','T2']:
   assert not triple(B(i,1),B(j),B('U12',1))
 for label,b1,b2 in [('down',1,0),('lepton',0,1)]:
  Y=triple(B('T2',b1),B('F15',b2),B('F34',1))
  M=s.Matrix(2,3,lambda i,j:Y.get((i,j,0),0))
  assert M.rank()==2
  print('VERIFIED',seed,label,'T2 x F15',M.tolist(),'rank',M.rank(),'T1 row zero')
 K=triple(B('S12'),B('S51'),B('S25'))
 print('VERIFIED',seed,'singlet cubic nonzeros',len(K),'flattening ranks',[s.Matrix(d,324//d,lambda i,j:K.get((i,j//12,j%12) if d==3 else (j//12,i,j%12) if d==9 else (j//9,j%9,i),0)).rank() for d in [3,9,12]])
 assert K
 if seed==1:
  with open('singlet.csv','w') as out:
   print('S12,S51,S25,coefficient',file=out)
   for key,value in K.items():print(*key,value,sep=',',file=out)

# U12 x S25 x F15. Lift F15 by a primitive on line 1, degree -1.
# The other correction, to S25, has two one-forms on line 1 in this product.
for seed in polys:
 def lift15(w,patch):
  a=Counter()
  for m,c in w.items():
   for n,h in polys[seed].items():
    x=add(m,n)
    assert x[0]+x[1]==-1
    if x[1-patch]>=0:a[x]+=(1 if patch else -1)*c*h
  return (0,a)
 P=B('U12',1);Q=B('S25');R=B('F15',1)
 W=[]
 for patch in [1,0]:
  tensor=triple(P,Q,[lift15(w,patch) for _,w in R])
  W.append(s.Matrix(12,3,lambda i,j:tensor.get((0,i,j),0)))
 assert W[0]==W[1]
 print('VERIFIED',seed,'U12 S25 F15 two cup orders, rank',W[0].rank(),'first nonzero',next(iter(W[0].todok().items()),None))
 if seed==1:open('mix.csv','w').write(''.join(','.join(map(str,v))+'\n' for v in W[0].tolist()))
