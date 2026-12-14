from itertools import product,combinations_with_replacement as cp
from functools import lru_cache as cache
import random
x,y=range(3),range(3,6)
@cache(None)
def M(a,b):
 return [i+j for i in cp(x,a) for j in cp(y,b)]
def deg(m):
 return sum(1 if i<3 else -1 for i in m),sum(i if i<3 else -i for i in m)%3
def rot(m,r=1):
 return tuple(sorted(i//3*3+(i+r)%3 for i in m))
def mul(m,n):
 return tuple(sorted(m+n))
def orbit(m):
 return sorted({rot(m,i) for i in range(3)})
def sym():
 return [m for m in M(3,3) if deg(m)[1]==0 and m==orbit(m)[0]]
def shape(w):
 assert len(w)==len(sym())
 return {z:v for m,v in zip(sym(),w) for z in orbit(m)}
def monad(v):
 a,b,*c=v
 rows=[]
 for i,coef in enumerate((a,b)):
  c0=c[6*i:6*i+6]
  s=[(0,3,3),(1,3,4),(2,3,5),(2,4,4),(1,5,5),(0,4,5)] if not i else [(0,0,3),(0,1,4),(0,2,5),(1,2,3),(2,2,4),(1,1,5)]
  for r in [0,2,1]:
   rows.append(({rot((3-3*i,),r):coef},{rot(m,r):v for m,v in zip(s,c0) if v}))
 return rows
def basis(r):
 return [(i,m) for i in range(r+1) for m in M(r+i,r+i)]
def relations(r,v,p):
 for j,f in enumerate(monad(v)):
  for i in range(r):
   d=r+i-1
   for m in M(d+int(j<3),d+int(j>=3)):
    yield {(k+i,mul(m,n)):a for k,poly in enumerate(f) for n,a in poly.items()}
 if p:
  for i in [1,2]:
   for m in M(i-1,i-1):
    yield {(i,mul(m,n)):a for n,a in p.items()}
def add(A,B,t,q):
 for k,y in B.items():
  a=(A.get(k,0)+t*y)%q
  if a:A[k]=a
  elif k in A:del A[k]
def reduce(A,R,q):
 for k in R:
  if k in A:add(A,R[k],-A[k],q)
 return A
def frame(rels,q):
 R={}
 for r in rels:
  a=reduce({k:x%q for k,x in r.items() if x%q},R,q)
  if a:
   i=max(a)
   c=pow(a[i],-1,q)
   R[i]={k:v*c%q for k,v in a.items()}
 return R
def column(B,ab,z,q):
 a,b=ab
 for k,m in B:
  if deg(m)[1]==b:
   A={}
   for j in range(3):add(A,{(k,rot(m,j)):1},pow(z,(-a*j)%3,q),q)
   yield A
def sectors(r,v,p,q,show=False):
 z=next(n for n in range(2,q) if pow(n,3,q)==1)
 R=frame(relations(r,v,p),q)
 B=[m for m in basis(r) if m not in R]
 V={}
 for ab in product(range(3),repeat=2):
  V[ab]=list(frame((reduce(m,R,q) for m in column(B,ab,z,q)),q).values())
 assert sum(len(b) for b in V.values())==len(B)
 if show: print(r,len(R),len(B),[len(b) for b in V.values()])
 return R,V
old=[-2,-1,0,0,0,-1,-1,2,0,1,-2,-2,1,2]
R=random.Random(1960)
P=shape([R.randrange(-19,20) for m in sym()])
if __name__=='__main__':
 print(sym())
 for V in [old,list(range(2,16)),[R.randrange(-8,9) for i in range(14)]]:
  print(V)
  for p in [None,P]:
   for q in [10009]:
    U,T=sectors(1,V,None,q,True)
    A,B=sectors(2,V,p,q,True)
def eff(a,b,R,q):
 C={}
 for (i,m),p in a.items():
  for (j,n),u in b.items():add(C,{(i+j,mul(m,n)):1},p*u,q)
 return reduce(C,R,q)
def score(v,w,q=10009,show=True):
 p=shape(w)
 U,T=sectors(1,v,None,q,show)
 A,B=sectors(2,v,p,q,show)
 if [len(b) for b in B.values()] != [0,0,0,1,0,0,1,0,0]: return
 Q,u,d,L,e,N=map(lambda a:T[(-a[0]%3,-a[1]%3)],[(2,1),(2,2),(0,2),(0,0),(2,0),(1,0)])
 ranks=[]
 for a,b,h in [(Q,u,2),(Q,d,1),(L,e,1),(L,N,2)]:
  gen=B[h,0][0]
  k=next(iter(gen))
  rows=[]
  for x in a:
   row={}
   for j,y in enumerate(b):
    d=eff(x,y,A,q)
    if d:
     t=d[k]*pow(gen[k],-1,q)%q
     add(d,gen,-t,q)
     assert not d,(h,d,gen,x,y)
     row[j]=t
   rows.append(row)
  r=len(frame(rows,q))
  if show:print(rows,r)
  ranks.append(r)
 return ranks
