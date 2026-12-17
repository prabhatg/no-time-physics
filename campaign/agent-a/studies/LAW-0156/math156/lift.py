from fractions import Fraction as F
from bench import *
from math import lcm
import sympy as sp
def rat(A,R):
 A=A.copy()
 for k,b in R.items():
  if k in A:
   t=A[k]
   for u,c in b.items():
    z=A.get(u,0)-t*c
    if z:A[u]=z
    elif u in A:del A[u]
 return A
def exact(rels):
 R={}
 for r in rels:
  p=rat(r,R)
  if p:
   m=max(p)
   R[m]={k:F(v,p[m]) for k,v in p.items()}
 return R
def tune(v):
 R=exact(relations(2,v,None))
 B=[m for m in basis(2) if m not in R]
 print('ambient dimensions',len(R),len(B))
 mat=[]
 for r in sym():
  p=shape([int(k==r) for k in sym()])
  u=[]
  for m in [(0,3),(1,4)]:
   A=rat({(2,mul(m,n)):w for n,w in p.items()},R)
   u.append([A.get(k,0) for k in B])
  mat.append([a-b for a,b in zip(*u)])
 T=sp.Matrix(mat).T
 print(T.shape,T.rank())
 print(T.rref()[0][:T.rank(),:])
 return T
if __name__=='__main__':
 for v in [list(range(2,16)),old]:
  T=tune(v)
