"""Mixed shear trace via the simple pole on the reducible graph divisor."""
from geometry import v,w
from bench import shape,monad
from flint import nmod_poly as poly,nmod_mat as mat
from itertools import combinations_with_replacement as cw,product
import json,csv
def flags(p,side):
 data=json.load(open('lines.json'))[side+str(p)]
 F,a,b,c,d,Jac=[poly(data[k],p) for k in ['F','a','b','c','d','J']]
 O=poly([],p); L=poly([1],p)
 def mul(x,y):return x*y%F
 def prod(seq):
  h=L
  for x in seq:h=mul(h,x)
  return h
 def inv(x):
  g,h,_=x.xgcd(F)
  assert g==1,('nonunit',g.degree())
  return h%F
 def tr(x):return int(mul(x,F.derivative())[188])
 def plus(a,b):
  return [x+y for x,y in zip(a+[O]*max(0,len(b)-len(a)),b+[O]*max(0,len(a)-len(b)))]
 def times(*seq):
  r=[L]
  for g in seq:
   a=[O]*(len(r)+len(g)-1)
   for i,x in enumerate(r):
    for j,y in enumerate(g):a[i+j]=a[i+j]+mul(x,y)
   r=a
  return r
 def addvec(x,y):return [u+v for u,v in zip(x,y)]
 def lag(n):
  M=mat([[pow(i,j,p) for j in range(n)] for i in range(n)],p).inv()
  return lambda vals:[sum((int(M[i,j])*y for j,y in enumerate(vals)),O) for i in range(n)]
 # Remaining equations at the node on the spectator cubic.
 X=[[O,L],[L],[b,a]]
 Y=[L,c,d]
 V=[[O],[L],[O,L]]
 from itertools import combinations
 G=[[[O] for j in range(k+1)] for k in range(4)]
 for m,val in shape(w).items():
  if side=='y':m=tuple(sorted((i+3)%6 for i in m))
  xx=times(*[X[i] for i in m[:3]])
  for k in range(4):
   for C in combinations((3,4,5),k):
    yy=times(*[V[m[j]-3] if j in C else [Y[m[j]-3]] for j in (3,4,5)])
    for j,z in enumerate(yy):G[k][j]=plus(G[k][j],[mul(t,z)*val for t in xx])
 assert not any(G[0][0])
 A,B=G[1]; negA=[-x for x in A]
 def homogenize(h):
  n=len(h)-1
  res=[O]
  for j,coeff in enumerate(h):
   res=plus(res,times(coeff,*([B]*(n-j)+[negA]*j)))
  return res
 q=homogenize(G[2]); g=homogenize(G[3])
 assert len(q)==10
 q=[mul(x,inv(q[9])) for x in q]
 lead=homogenize(G[2])[9]
 def rem(x):
  t=x.copy()
  while len(t)>9:
   z=t.pop()
   for j in range(9):t[len(t)-9+j]-=mul(q[j],z)
  return t+[O]*(9-len(t))
 def invert(h):
  cols=[rem([O]*j+h) for j in range(9)]
  M=[[cols[j][i] for j in range(9)]+[L if i==0 else O] for i in range(9)]
  for k in range(9):
   u=inv(M[k][k])
   M[k]=[mul(u,x) for x in M[k]]
   for i in range(9):
    if i!=k:M[i]=[x-mul(M[i][k],y) for x,y in zip(M[i],M[k])]
  ans=[r[9] for r in M]
  assert rem(times(ans,h))==[L]+8*[O]
  return ans
 invert(B)
 invert([i*z for i,z in enumerate(q) if i])
 gi=invert(g)
 print(p,'unit B, leading coefficient, discriminant and remaining cubic for 189 x 9 flags',flush=True)
 # Flatten the 189 by 9 algebra. T=m+axis separator, a deterministic primitive-element test.
 U=poly([0,1],p)
 def vector(row):
  return [int(coef[i]) for coef in row for i in range(189)]
 rows=[]; row=[L]+[O]*8
 for j in range(1702):
  rows.append(vector(row))
  row=rem([O]+row)
 M=mat(rows[:-1],p)
 if M.rank()!=1701:
  print('m not separating, shift by axis')
  rows=[];row=[L]+[O]*8
  for j in range(1702):
   rows.append(vector(row))
   row=addvec(rem([O]+row),[mul(U,x) for x in row])
  M=mat(rows[:-1],p)
 assert M.rank()==1701
 W=[[f]+[O]*8 for f in [a,b,c,d]]+[[O,L]+[O]*7,rem(times(negA,invert(B)))]
 C=mat([rows[-1]]+[vector(r) for r in W],p)*M.inv()
 coords=[poly([int(C[k,j]) for j in range(1701)],p) for k in range(7)]
 T=poly([0]*1701+[1],p)-coords[0]
 assert T.gcd(T.derivative())==1
 print('primitive and square-free',p,side,flush=True)
 return T,coords[1:]
if __name__=='__main__':
 import sys
 p=int(sys.argv[1]); side=sys.argv[2]
 F,coords=flags(p,side)
 json.dump([[int(t) for t in g.coeffs()] for g in [F,*coords]],open(side+str(p)+'.tmp','w'))
