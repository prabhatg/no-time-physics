"""Koszul E1 on P1^4 x P5. Coefficients integral, lower bounds from modular pivots."""
from geometry import *
from functools import lru_cache
import hashlib
prime=1000003
odd=(0,2,4,6,8,9,10)
eq=(1,0,1,0,1,0)
lift=(0,0,0,1,1)
@lru_cache(None)
def mon(z,n):
 if z<0:return tuple(tuple(-j-1 for j in m) for m in mon(-z-n,n)) if z<=-n else ()
 if n==1:return ((z,),)
 return tuple((j,*m) for j in range(z+1) for m in mon(z-j,n-1))
def basis(z):
 for t in product(*(mon(int(j),d+1) for j,d in zip(z,D))):yield sum(t,())
def sign(m):return sum(m[i] for i in odd)%2
def poly(i,seed):
 for m in basis(Q[i]):
  if sign(m)==eq[i]:
   yield m,int.from_bytes(hashlib.sha256(bytes([i,seed,*m])).digest()[:2],'big')%101-50
def page(l,tw,seed=1):
 B={}
 for z,t,h,w in terms(l):
  I=tuple(int(j)-1 for j in z)
  for m in basis(w):B[I,m]=t,(tw+sign(m)+sum(eq[i] for i in I))%2
 arrows={}
 P=[list(poly(i,seed)) for i in range(6)]
 for k,(I,m) in enumerate(B):
  y={}
  for j,i in enumerate(I):
   J=I[:j]+I[j+1:]
   for r,c in P[i]:
    n=(J,plus(m,r))
    if n in B:
     assert B[n]==(B[I,m][0]+1,B[I,m][1])
     y[n]=(-1)**j*c
  arrows[I,m]=y
 return B,arrows
def rank(cols,p=prime):
 piv={}
 for col in cols:
  v={i:x%p for i,x in col.items() if x%p}
  while v:
   i=min(v);a=v[i]
   if i not in piv:
    inv=pow(a,-1,p)
    piv[i]={j:x*inv%p for j,x in v.items()}
    break
   for j,x in piv[i].items():
    q=(v.get(j,0)-a*x)%p
    if q:v[j]=q
    else:v.pop(j,None)
 return len(piv)
def hom(l,tw,seed=1,verbose=False):
 B,A=page(l,tw,seed)
 for col in A.values():
  s=Counter()
  for j,x in col.items():
   for i,y in A[j].items():s[i]+=x*y
  assert not any(s.values())
 dim=Counter(B.values())
 r={k:rank([A[j] for j in B if B[j]==k]) for k in dim}
 H={k:dim[k]-r[k]-r.get((k[0]-1,k[1]),0) for k in sorted(dim)}
 if verbose:print('E1 and ranks',[(k,dim[k],r[k]) for k in sorted(dim)])
 return {k:v for k,v in H.items() if v}
def fields():
 for i in range(5):
  yield 'T'+str(i+1),L[i],lift[i]
  for j in range(5):
   if i<j:yield 'F'+str(i+1)+str(j+1),plus(L[i],L[j]),lift[i]^lift[j]
   if i!=j:yield 'S'+str(i+1)+str(j+1),plus(L[i],neg(L[j])),lift[i]^lift[j]
if __name__=='__main__':
 for n,l,t in fields():
  h=hom(l,t,verbose=n in ['F45','S43','S42'])
  print(n,h)
