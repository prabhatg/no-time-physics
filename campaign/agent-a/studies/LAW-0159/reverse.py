"""Swap the two rulings, change which 189 curves and 1701 flags enter."""
import trace159 as t
from geometry import v,w
from bench import monad,rot
import csv,json
# exchange x and y, and exchange the two source blocks
def swap(m):return tuple(sorted((i+3)%6 for i in m))
def swapped(v):
 return v[:2][::-1]+[v[i] for i in [8,9,10,13,12,11,2,3,4,7,6,5]]
t.v=swapped(v)
def swapShape(w):return {swap(m):y for m,y in shape(w).items()}
from bench import shape
t.shape=swapShape
for j,(r,s) in enumerate(monad(t.v)):
 for f,g in zip((r,s),monad(v)[(j+3)%6]):assert f=={swap(m):y for m,y in g.items()}
# Shearing the new x columns is equivalent to the opposite original shift.
class Data:
 @staticmethod
 def load(f):
  a=json.load(f)
  return {'x'+k[1:]:v for k,v in a.items() if k.startswith('y')}
t.json=Data
class Writer:
 def __init__(self):self.rows={}
 def writerow(self,r):self.rows[tuple(r[:3])]=r[3:]
orig={tuple(map(int,r[:3])):list(map(int,r[3:])) for r in csv.reader(open('mixedtraces.csv'))}
for p in (10009,10039):
 wr=Writer()
 t.compute(p,wr)
 for k in (1,2):
  pairs=[(orig[p,k,i][j],wr.rows[p,k,j][i]) for i in range(90) for j in range(90)]
  ratio=next(y*pow(x,-1,p)%p for x,y in pairs if x)
  print('reversed/all entries',p,k,ratio,sum((x*ratio-y)%p!=0 for x,y in pairs))
  assert ratio==(-1)**k%p and all((x*ratio-y)%p==0 for x,y in pairs)
