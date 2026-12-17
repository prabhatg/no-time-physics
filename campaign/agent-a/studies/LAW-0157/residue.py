"""Characteristic-zero evaluation in a basis adapted to the missing ambient direction."""
from lift import *
from geometry import v,w
from quartic import labels
from itertools import combinations
slots=[(0,0,4,5),(0,1,3,4),(0,0,3,3)]
def rep(i,h):
 # Pairs (a,b) denote a + b omega, no division by orbit length.
 return {(1,rot(slots[i],j)):[(1,0),(0,1),(-1,-1)][-j*h%3] for j in range(3)}
def times(a,b):
 x,y=a;u,v=b
 return x*u-y*v,x*v+y*u-y*v
def minus(a,b):return a[0]-b[0],a[1]-b[1]
def det(a,b,c,d):return minus(times(a,d),times(b,c))
def dual():
 tag=(-1,())
 R={}
 for row,(j,i,m) in zip(relations(2,v,None),labels()):
  if (j,i,m)==(0,1,(0,0,0,3,3)):row[tag]=1
  res=rat(row,R)
  if res:
   k=max(res);assert k!=tag
   R[k]={u:F(c,res[k]) for u,c in res.items()}
 assert len(R)==351
 return R,tag
def compute():
 R,tag=dual()
 def entry(i,j,h):
  a=rep(i,2);b=rep(j,h)
  vals=[]
  for l in range(2):
   d={}
   for (_,m),x in a.items():
    for (_,n),y in b.items():
     k=(2,mul(m,n))
     d[k]=d.get(k,0)+times(x,y)[l]
   r=rat(d,R)
   vals.append(-r.pop(tag,0))
   assert not r
  return tuple(vals)
 M=[[entry(i,j,2) for j in range(3)] for i in range(2)]
 N=[[entry(i,j,0) for j in range(3)] for i in range(2)]
 assert M[0][1]==M[1][0]
 return M,N
def form(M,N):
 return [[minus(M[i][j] if l==2 else (0,0),N[i][l] if j==2 else (0,0)) if k==2 else (0,0)
          for j,l in product(range(3),repeat=2)] for i,k in combinations(range(3),2)]
if __name__=='__main__':
 T=tune(v)
 assert T.rank()==1 and T*sp.Matrix(w)==sp.zeros(T.rows,1)
 assert T*sp.Matrix([-2,-1,1,1,1,2,2,2,0,0,-1,0])==sp.zeros(T.rows,1)
 M,N=compute()
 for name,H in [('M',M),('N',N)]:
  d=det(*H[0][:2],*H[1][:2]);assert any(d)
  print(name,[[tuple(map(str,c)) for c in row] for row in H],'det',tuple(map(str,d)))
 for row in form(M,N):print([tuple(map(str,c)) for c in row])
