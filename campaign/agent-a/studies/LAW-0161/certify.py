"""Arithmetic audit generator, including every coefficient of the fixed-point factorization."""
from bench import sym,orbit
from geometry import w
from itertools import combinations
import csv
print('''import Std
namespace Check161
set_option maxHeartbeats 4000000
def prod (r s u v : Int) := (r*u-s*v, r*v+s*u-s*v)
def norm (x y : Int) := x*x-x*y+y*y
def dot (xs ys : List Int) : Int := ((xs.zipWith (· * ·) ys).sum)''')
def check(name,cs):
 print(f'theorem {name} : '+ ' ∧ '.join(cs)+' := by decide +kernel')
 print('#print axioms '+name)
Q={k:[] for k in ['012','013','023','123']}
D={}
for r in csv.DictReader(open('jump.csv')):
 t,i,m,a,b=r.values();D.setdefault((t,i),[]).append((int(a),int(b)))
for tri in Q:
 h={'012':1,'013':2,'023':0,'123':None}[tri]
 if h is None:F=[(1,0)]+[(0,0)]*11
 else:
  v=[0,0,-h,0,0,h];F=[]
  for a in sym():
   exps=[sum(v[j] for j in z)%3 for z in orbit(a)]
   F.append((exps.count(0)-exps.count(2),exps.count(1)-exps.count(2)))
 f,g=[sum(a*b for a,b in zip(w,vals)) for vals in zip(*F)]
 cs=[f'dot {w} {list(vals)} = {z}' for vals,z in zip(zip(*F),(f,g))]
 check('point'+tri,cs+[f'norm ({f}) ({g}) ≠ 0'])
 for k in combinations(tri,2):
  tag=''.join(k)
  row=D[tri,tag]
  r,s=[z//F[0][0] for z in row[0]]
  Q[tri].append((r,s))
  for j in (0,6):
   check('term'+tri+'_'+tag+'_'+str(j),[f'prod ({r}) ({s}) ({a}) ({b}) = ({u},{v})' for (a,b),(u,v) in list(zip(F,row,strict=True))[j:j+6]])
 cs=[f'norm ({a}) ({b}) ≠ 0' for a,b in Q[tri]]
 a,b=map(sum,zip(*Q[tri]))
 sign='=' if tri=='123' else '≠'
 check('quad'+tri,cs+[f'norm ({a}) ({b}) {sign} 0'])
print('end Check161')
