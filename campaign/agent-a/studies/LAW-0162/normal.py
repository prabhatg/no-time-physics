from rank import *
from geometry import test as smooth
import sympy as s
import z3 as z
assert sum(a*b for a,b in zip(H,w))==0
checks=0
def check(name,status,*args):
 global checks
 solver=z.Solver();solver.set(timeout=15000);solver.add(*args)
 r=solver.check()
 assert r==status,(name,r)
 print(name,r)
 checks+=1
def ints(t):
 assert all(x.denominator==1 for x in t)
 return list(map(int,t))
C=[q for t in T.values() for q in t]
assert len(augment({},C))==12
y=[dot(q) for q in C]
for i,c in enumerate(chars):
 print('weak test',c,[ints(dot(v)) for v in T[c]])
a,b,c,d=[ints(i)[0] for i in y[:4]]
print('trivial det',a*d-b*c)
assert a*d-b*c and all(y)
# H after row and column changes. A nonzero trivial block cannot
# annihilate all these directions even just for left multiplication.
x=z.Reals('x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11')
cond=[a*x[0]+b*x[1]==0,a*x[2]+b*x[3]==0,c*x[0]+d*x[1]==0,c*x[2]+d*x[3]==0]
for i,v in enumerate(y[4:]):
 u,t=ints(v);cond+=[(u*u-u*t+t*t)*x[i+4]==0]
for i,q in enumerate(x):
 check('normal-support-'+str(i),z.unsat,*cond,q!=0)
def matrix(point):
 P=shape(point)
 return s.Matrix([[P.get(m+n,0) for m in M(3,0)] for n in M(0,3)])
new=w[:]
new[6]=-new[4]-new[5]
new[0]-=sum(a*b for a,b in zip(H,new))//H[0]
assert sum(a*b for a,b in zip(H,new))==0
print('positive shape',new)
for name,point,r in [('parent',w,10),('control',new,9)]:
 N=matrix(point)
 print(name,'cubic',N.rank(),'det',N.det())
 assert N.rank()==r
 for p in (10009,10039):
  from flint import nmod_mat
  assert nmod_mat([list(map(int,row)) for row in N.tolist()],p).rank()==r
  if r==9:smooth(trial(0),point,p)
 if r==9:
  e,=N.nullspace(); f,=N.T.nullspace()
  L=s.Matrix([[(f.T*matrix(q)*e)[0] for q in s.eye(12).tolist()]])
  print('extension class / dual',list(e),list(f),'covector',list(L))
  assert L==s.Matrix([[0]*4+[3]*3+[0]*5]) and L.col_join(s.Matrix([H])).rank()==2
  assert (L*s.Matrix(point))[0]==0
  for q in [s.eye(12)[:,i] for i in (0,1,2,3,7,8,9,10)]+[s.eye(12)[:,i]-s.eye(12)[:,4] for i in (5,6)]:
   assert (L*q)[0]==0
  print('shape-slice w11 fixed, drift w0',H[0])
check('wall index',z.unsat,z.Int('q')*6==-27)
for u in [0,1]:
 for t in [0,1]:
  check(f'wall primitive {u}{t}',z.unsat,z.Int('k')%2==u,z.Int('l')%2==t,(z.Int('k')*z.Int('l')*(z.Int('k')+z.Int('l')))%2==1)
print('checks',checks)
