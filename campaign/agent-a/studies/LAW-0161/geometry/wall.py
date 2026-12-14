"""Independent fixed-witness cohomology and abelian hidden screens."""
from itertools import product,combinations,combinations_with_replacement as cp
from functools import cache
from flint import nmod_mat
import z3 as z
W=[-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931]
def rot(m,r):
 return tuple(sorted((t//3)*3+(t+r)%3 for t in m))
def orbit(m):return [rot(m,r) for r in range(3)]
@cache
def mon(u,v):
 if min(u,v)<0:return []
 return [x+y for x in cp(range(3),u) for y in cp(range(3,6),v)]
def phase(m):return (sum(m[:3])-sum(m[3:]))%3
reps=[m for m in mon(3,3) if phase(m)==0 and m==min(orbit(m))]
P={n:t for m,t in zip(reps,W,strict=True) for n in orbit(m)}
def square(b,p):
 # domain indexed by divided-power dual x monomials and ordinary y.
 # target is its dual after swapping exponents, up to labels.
 basis=mon(b,b-3)
 groups=[[m for m in basis if sum(m)%3==k] for k in range(3)]
 result=[]
 for k,group in enumerate(groups):
  rowbasis={m:i for i,m in enumerate(mon(b-3,b)) if sum(m)%3==k}
  rows={m:i for i,m in enumerate(rowbasis)}
  M=nmod_mat(len(rows),len(group),p)
  for j,q in enumerate(group):
   for m,w in P.items():
    x=list(q[:b])
    try:
     for t in m[:3]:x.remove(t)
    except ValueError:continue
    r=tuple(x)+tuple(sorted(q[b:]+m[3:]))
    M[rows[r],j]=w
  det=int(M.det())
  result.append((len(group),det))
  assert det
 print('square',b,p,len(basis),result)
for b in range(3,10):
 for p in (10009,10039):square(b,p)
def check(title,*conds):
 S=z.Solver();S.add(*conds);g=S.check()
 print(title,g)
 assert g==z.unsat
a,b,k,m=z.Ints('a b k m')
# a>=b. Drop k>=1 and b>=1 factors in monotone inequalities.
check('positive small side',a>=b,b>=1,b*(2*a-b)<=6,z.Or(b>2,a>3))
check('lattice',k>=1,k<=6,m*m<=4*k,z.Or(m>4,m< -4))
for a,b in [(a,b) for a in range(1,4) for b in range(1,a+1) if (a,b)!=(2,2)]:
 for k in range(1,7):
  if k*max(b*(2*a-b),a*(2*b-a))>6:continue
  for m in range(1,5):
   if m*m>4*k:continue
   x,y=m*a,m*b
   assert x==y or y<=2
   # both orientations h1(-x,y), h1(-y,x)
   h=0 if x==y or x<3 else len(mon(y,x-3))
   print('outer screen',a,b,k,m,0,h)
for p in [10009,10039]:
 for r in (1,2):
  def f(i):
   u,v,w=[(0,3,3),(1,3,4),(2,3,5)] if i<3 else [(0,0,3),(0,1,4),(0,2,5)]
   rest=[(2,4,4),(1,5,5),(0,4,5)] if i<3 else [(1,2,3),(2,2,4),(1,1,5)]
   tail=[0,0,0,1,2,1] if i<3 else [0,1,1,1,2,2]
   return [{((3,) if i<3 else (0,)):1},{t:k for t,k in zip([u,v,w]+rest,tail) if k}]
  for a in range(1,r+1):
   b=15*a//7
   entries=[];rows={};n=0
   for I in combinations(range(6),r):
    l=sum(i<3 for i in I)
    for e in mon(l-a,b+r-l):
     for j,i in enumerate(I):
      for row,poly in enumerate(f(i)):
       for g,c in poly.items():
        key=(I[:j]+I[j+1:],row,tuple(sorted(e+rot(g,i%3))))
        assert sum(t<3 for t in key[-1])<=2
        entries.append((rows.setdefault(key,len(rows)),n,c*(-1)**j))
     n+=1
   M=nmod_mat(len(rows),n,p)
   for i,j,c in entries:M[i,j]=c
   assert M.rank()==n
   print('visible extra twist',r,a,b,p,n)
a,b,r=z.Ints('a b r')
check('retained twists',1<=r,r<=3,a<=r,b<=r,15*a+7*b>=0,a+b<0,z.Or(a<=0,b< -6))
check('dual C2 possibilities',a<=3,b<=3,15*a+7*b>=0,a+b<0,b<=-5,a!=3)
check('sphere',a>=0,b>=0,a+b>0,2*b<=a,b>0,a+b<3)
