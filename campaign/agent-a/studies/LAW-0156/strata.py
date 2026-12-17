"""Explore simultaneous Higgs jumps on the fixed repaired map."""
from atlas import *
from fractions import Fraction as F
from sympy import Matrix,ilcm
import sys
sys.path.insert(0,'math156')
import geometry as G
def rational(rows):
 L=[]
 for r in rows:
  z=[[F(x) for x in pair(c)] for c in r]
  for a in zip(*z):
   if any(a):
    d=ilcm(*[i.denominator for i in a])
    L.append([int(d*i) for i in a])
 return Matrix(L)
def main():
 H=[h for h in chars[1:] if h<opp(h)]
 for v in [tuple(range(1,15)), (1,2,3,6,7,2,4,1,5,8,1,2,9,5), special[:4]+(1,)+special[5:], special]:
  M=dm([line(v,h) for h in H])
  print('ambient rank test only',v,'normals rank',M.rank())
  assert M.rank()==3
 for idx in [(1,),(0,1),(0,1,2)]:
  A=rational([line(special,H[j]) for j in idx])
  X=A.nullspace()
  print('vanish',idx,'rational rank',A.rank(),'kernel',len(X))
  v=sum(((j+1)*x for j,x in enumerate(X)),Matrix.zeros(12,1))
  w=[int(c) for c in (v*ilcm(*[x.q for x in v]))]
  assert all(sum(int(x)*y for x,y in zip(w,r))==0 for r in A.tolist())
  print('coefficients',w)
  cnt=[restriction(special,h,polynomial(w)) for h in chars]
  print('sector dimensions',cnt)
  assert sum(cnt[1:])=={1:2,2:4,3:8}[len(idx)]
  G.test(G.v,w)
if __name__=='__main__':main()
