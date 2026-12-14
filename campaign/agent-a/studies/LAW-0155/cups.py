"""Projected cochains and upstairs residues. Indices are zero based."""
from cech import *
import csv,json
zero=(0,0); weak=(0,1)
def character(ab):return ''.join(map(str,ab))
def residue(A,B):
 out=0
 for (k,e,m),a in A.items():
  # For an AW product on both vertices, a left singleton must be 1.
  if 2 in m:continue
  n=tuple(2 if t==3 else 3 for t in m)
  b=B.get((1-k,tuple(-1-t for t in e),n),0)
  if b:out+=a*b*merge(m,n)[1]*sign(k*q(n))
 return out
def compute(seed,pivot):
 setseed(seed)
 @cache
 def B(name,ab):return [lift(*w,pivot) for w in reps(name,ab,seed)]
 def C(a,b,c):return residue(a,cup(c,b))
 def tri(a,b,c):
  ans=C(a,b,c)
  assert ans==residue(cup(b,a),c)
  assert ans==-residue(cup(a,b),c)
  return ans
 ext=B('S25',zero)
 M={};Y={}
 for h in [(0,1),(1,0),(1,1)]:
  hu,=B('Hu',h)
  A=s.Matrix([[tri(x,hu,y) for x in ext] for y in B('F45',h)])
  assert A.shape==(2,3)
  M[h]=A
  for q0 in product(range(2),repeat=2):
   u0=tuple(a^b for a,b in zip(q0,h))
   left=B('T2',q0)+B('T4',q0);right=B('T2',u0)+B('T4',u0)
   U=s.Matrix(3,3,lambda i,j:(1 if i<2 else -1)*tri(left[i],hu,right[j]) if (i<2)!=(j<2) else 0)
   Y[h,q0]=U
   if (h,u0) in Y:assert Y[h,u0].T==U
  assert not any(C(x,hu,y) for x in ext for y in B('F45',zero))
 return M,Y
def vec(m):
 n,=m.nullspace()
 vals=[int(x) for x in n*s.ilcm(*[int(x.q) for x in n])]
 import math
 return [v//math.gcd(*vals) for v in vals]
if __name__=='__main__':
 w=csv.writer(open('tensors.csv','w'),lineterminator='\n')
 w.writerow(['seed','tensor','H','left','i','j','residue'])
 for seed in seeds:
  M,Y=compute(seed,False)
  assert (M,Y)==compute(seed,True)
  print(seed,'pivots match')
  for h,m in M.items():
   print('mixing',h,m.tolist(),'rank',m.rank())
   for i,j in product(range(2),range(3)):w.writerow([seed,'mix',character(h),character(h),i,j,m[i,j]])
  for (h,q0),y in Y.items():
   for i,j in product(range(3),repeat=2):w.writerow([seed,'up',character(h),character(q0),i,j,y[i,j]])
  print('projected up',Y[weak,weak].tolist(),'rank',Y[weak,weak].rank())
  print('all up ranks',Counter(m.rank() for m in Y.values()))
  A=M[weak]
  if A.rank()==2:
   v=s.Matrix(vec(A))
   assert not any(A*v)
   print('kernel primitive',list(v),'ranks from that extension',[int(any(m*v)) for m in M.values()])
   print('all-stack rank',s.Matrix.vstack(*M.values()).rank())
  print('upstairs characters under first extension basis vector',[int(any(m[:,0])) for m in M.values()])
