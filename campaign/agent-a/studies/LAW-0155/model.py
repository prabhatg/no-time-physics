"""Exact Z2 x Z2 Koszul character calculation adapted from LAW-0152."""
from itertools import product,combinations,permutations
from functools import cache
from collections import Counter
import hashlib,sympy as s
L=[(-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1)]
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
  v=int.from_bytes(hashlib.sha256(str((seed,j)).encode()).digest()[:2],'little')%41-20 or 1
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

seeds=(155,15507)
polys={i:equation(i) for i in seeds}
fields={'T'+str(i+1):l for i,l in enumerate(L)}
fields.update({'F'+str(i+1)+str(j+1):add(L[i],L[j]) for i,j in combinations(range(5),2)})
fields.update({'S'+str(i+1)+str(j+1):add(L[i],neg(L[j])) for i,j in permutations(range(5),2)})
fields['Hu']=neg(fields['F24'])
def reps(name,ab,seed):return cohom(fields[name],*ab,seed)[1]
def main():
 import csv
 w=csv.writer(open('cohomology.csv','w'),lineterminator='\n')
 w.writerow(['seed','bundle','degree','00','01','10','11'])
 for seed in seeds:
  for k,v in fields.items():
   h=[cohom(v,*ab,seed)[0] for ab in product(range(2),repeat=2)]
   w.writerow([seed,k,' '.join(map(str,v)),*[' '.join(map(str,r)) for r in h]])
   if seed==seeds[0] and any(a[1] for a in h):print(k,[r[1] for r in h],[(a,len(b)) for a,b in reps(k,(0,1),seed)])
  print(seed,'verified all character dimensions and maximal ranks')
if __name__=='__main__':main()
