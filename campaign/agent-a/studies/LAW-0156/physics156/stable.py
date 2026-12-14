"""Twisted determinant test, independent of bicubic equation. Input is f in Eq. (5.26) convention."""
import itertools as it
from collections import defaultdict
from functools import cache
from sympy import SparseMatrix
import z3
@cache
def mon(a,b):
 if a<0 or b<0:return []
 return [x+y for x in it.combinations_with_replacement(range(3),a) for y in it.combinations_with_replacement(range(3,6),b)]
def make(a,b,c1,c2,c3,c4,c5,c6,d1,d2,d3,d4,d5,d6):
 f=[]
 for f0,f1 in [
  ({(3,):a},{(0,3,3):c1,(1,4,3):c2,(2,5,3):c3,(2,4,4):c4,(1,5,5):c5,(0,4,5):c6}),
  ({(0,):b},{(3,0,0):d1,(1,4,0):d2,(2,5,0):d3,(1,2,3):d4,(2,2,4):d5,(1,1,5):d6})]:
  for sh in [0,2,1]:
   f.append([{tuple(sorted((i//3)*3+(i+sh)%3 for i in e)):c for e,c in m.items() if c} for m in (f0,f1)])
 return f
def inject(f,r,t):
 # All target bidegrees sum to at most 5, so no hypersurface reductions.
 cols=0
 rows={}; entries={}
 for I in it.combinations(range(6),r):
  a=t+sum(i<3 for i in I);b=r-a
  for k in mon(a,b):
   for j,i in enumerate(I):
    for q,poly in enumerate(f[i]):
     for e,c in poly.items():
      key=I[:j]+I[j+1:],q,tuple(sorted(k+e))
      row=rows.setdefault(key,len(rows))
      entries[row,cols]=(-1)**j*c
   cols+=1
 M=SparseMatrix(len(rows),cols,entries)
 return M.to_DM().rank(),cols
def certify(name,f):
 print(name)
 for r in (1,2):
  for t in range(-r,r+1):
   rk,dim=inject(f,r,t)
   print('rank',r,'twist',t,'map rank',rk,'source dimension',dim)
   assert rk==dim
def structural():
 # det F = O(a,b) positive or zero slope for J=(1,1).
 # A component O(i,r-i) in wedge^r B contains a nonzero image.
 a,b,i,r=z3.Ints('a b i r')
 S=z3.Solver();S.add(1<=r,r<=3,0<=i,i<=r,a+b>=0,i>=a,r-i>=b)
 # A section twisting by (-a,-b) multiplies by a section of (0,a+b) to give (-a,a).
 S.add(z3.Or(-a < -r,-a > r))
 assert S.check()==z3.unsat
 print('omitted determinant twists UNSAT')
 # On P² x P², H¹(O_X(t-k,-t-k)) injects into H²(O(t-k-3,-t-k-3)).
 t,k=z3.Ints('t k')
 S=z3.Solver();S.add(t>=-3,t<=3,k>=1,k<=2)
 S.add(z3.Or(t-k-3>=0,-t-k-3>=0))
 assert S.check()==z3.unsat
 print('rank 3 obstruction to H¹(C* twist) vanishing UNSAT')
 # topology
 def d(v,w,u):
  return 3*((sum(v)*sum(w)*sum(u))-sum(x*y*z for x,y,z in zip(v,w,u)))
 B=3*[(1,0)]+3*[(0,1)];C=[(1,1),(2,2)]
 def diff(fun):return sum(map(fun,B))-sum(map(fun,C))
 assert [diff(lambda v:v[i]) for i in (0,1)]==[0,0]
 assert [-diff(lambda v:d(v,v,w)) for w in ((1,0),(0,1))]==[36,36]
 assert diff(lambda v:d(v,v,v))==-162
 print('c2=(18,18) c3=-54 index=-27')
coeff=(-2,-1,0,0,0,-1,-1,2,0,1,-2,-2,1,2)
candidate=(1,1,0,0,0,1,2,1,1,1,1,1,2,2)
if __name__=='__main__':
 structural()
 certify("candidate",make(*candidate))
 certify('cyclic reading',make(*coeff))
 printed=make(*coeff)
 assert printed[1][1][(1,3,3)]==-1
 printed[1][1][(1,3,3)]=1
 certify('printed, no cyclic equivariance assumed',printed)
 # Negative control. A proportional lower row is not a surjective monad.
 bad=make(-2,-1,*([0]*12))
 assert inject(bad,1,0)==(9,18)
 print('negative control loses nine ranks')
