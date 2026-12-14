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
from screen import trial
def tune(v):
 R=exact(relations(2,v,None))
 B=[m for m in basis(2) if m not in R]
 print('ambient',len(R),len(B))
 def col(r):
  p=shape([int(k==r) for k in sym()])
  for j in (4,5):
   A=[rat({(2,mul(m,n)):w for n,w in p.items()},R) for m in orbit((0,j))]
   for k in B:yield sum(a.get(k,0) for a in A)
 T=sp.Matrix([list(col(r)) for r in sym()]).T
 print('conditions',T.rank(),T.rref()[0][:T.rank(),:])
 return T
