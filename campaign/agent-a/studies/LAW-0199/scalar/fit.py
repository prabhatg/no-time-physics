"""Proposals only. Unprojected sparse matrix by occupation combinations."""
import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.optimize import root
from functools import lru_cache
from math import sqrt
odd=set(range(1,8,2))
@lru_cache(None)
def setup(a,b,sea):
 def configs(q):
  if sea:return [frozenset(x) for x in combinations(range(8),q+4)]
  return [frozenset(odd.union(x)) for x in combinations(range(0,8,2),q)]
 states=[(x,y) for x in configs(a) for y in configs(b)]
 ids={x:i for i,x in enumerate(states)}
 n=len(states)
 hops=[[],[]];T=[];M=[];D=[]
 for i,(x,y) in enumerate(states):
  M.append(len(x^odd)+len(y^odd))
  D.append(len((x^odd)&(y^odd)))
  T.append(ids[tuple(frozenset((k+2)%8 for k in u) for u in (x,y))])
  for off,term in enumerate(hops,1):
   for l,q in enumerate((x,y)):
    for k in q:
     j=(k+off)%8
     if j not in q:
      state=[x,y];state[l]=(q-{k})|{j}
      if tuple(state) in ids:term.append((i,ids[tuple(state)]))
 def mat(edges):
  if not edges:return coo_matrix((n,n)).tocsr()
  r,c=zip(*edges)
  A=coo_matrix((-np.ones(len(edges)),(r,c)),shape=(n,n)).tocsr()
  return A+A.T
 V=coo_matrix((np.ones(n),(T,range(n))),shape=(n,n)).tocsr()
 return np.array(M),np.array(D),mat(hops[0]),mat(hops[1]),V
def value(a,b,sea,x,k):
 d,t,u=x
 M,D,H,J,T=setup(a,b,sea)
 if len(M)==1:return 0
 A=diags(d*M-u*D)+H*(.625*sea)+J*t
 if k:A=A+10*T@T
 return eigsh(A,which='SA',k=1,v0=np.random.default_rng(8).normal(size=len(M)),tol=2e-12,return_eigenvectors=False)[0]+10*k
def eq(x,sea):
 vac=value(0,0,sea,x,0)
 return [value(1,0,sea,x,0)-vac-1,value(1,0,sea,x,1)-vac-sqrt(2),value(1,1,sea,x,0)-vac-1.875]
if __name__=='__main__':
 for sea in (0,1):
  y=root(eq,[1.42,.21,.39] if not sea else [1.25,.07,.6],args=(sea,))
  print(y.success,y.x,y.fun)
  assert y.success and min(y.x)>0
  z=[1.11570472,.03979997,.41633638] if sea else [1.41421356,.20710678,.37527293]
  assert max(abs(a-b) for a,b in zip(z,y.x))<1e-6
