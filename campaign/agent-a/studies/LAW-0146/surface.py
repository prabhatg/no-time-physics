from itertools import *
from collections import defaultdict,Counter
from functools import lru_cache
I=range(4)
r={0:(-1,0,0),1:(-1,0,0),10:(1,3,0),11:(1,0,3),12:(1,1,1)}
for i in I:r[2+i]=(0,1,0);r[6+i]=(0,0,1)
d=[]
for i in I:
 d.extend([(0,2+i,(i,),()),(1,6+i,(),(i,)),(2+i,10,(i,i),()),(6+i,11,(),(i,i)),(2+i,12,(),(i,)),(6+i,12,(i,),())])
R=[(0,12,(),()),(1,12,(),())]
F=[(i,i,(j,),(j,)) for i in r for j in I]
@lru_cache(None)
def P(k):
 return [t for t in combinations_with_replacement(I,k) if t.count(3)<3] if k>=0 else []
@lru_cache(None)
def M(t,w):
 u=tuple(sorted(t+w))
 if u.count(3)<3:return [(u,1)]
 return [(tuple(sorted(u[:-3]+(j,)*3)),-1) for j in range(3)]
@lru_cache(None)
def N(t,w):
 return [(v,a) for v in P(len(t)-len(w)) for b,a in M(v,w) if b==t]
H=defaultdict(list)
for i,j,s in product(r,r,range(2)):
  a,b,c=r[i];e,f,g=r[j]
  for x,y in product(P(f-b-s),P(c-g+s-1)):H[e-a-s].append((i,j,s,x,y))
print({k:len(v) for k,v in H.items()})
def elt(i,j,s,x,y):
 A=defaultdict(int)
 for B,post,pre,t in ([(d,-1,(-1)**(r[j][0]-r[i][0]),1),(F,1,0,0)] if s else [(d,1,-(-1)**(r[j][0]-r[i][0]),0),(R,-1,1,1)]):
  for m,n,dx,dy in B:
   if m!=j and n!=i:continue
   for (u,a),(v,b) in product(M(x,dx),N(y,dy)):
    if m==j:A[i,n,t,u,v]+=post*a*b
    if n==i:A[m,j,t,u,v]+=pre*a*b
 return {k:int(v) for k,v in A.items() if v}
w=[0,0,1,2]
W={i:(w[i-2] if 2<=i<=5 else -w[i-6] if 6<=i<=9 else 0) for i in r}
def wt(t):
 i,j,s,x,y=t
 return (W[i]-W[j]+sum(w[k] for k in x)+1*sum(w[k] for k in y))%3
for p in sorted(H):
 U={};l=1009
 for t in H[p]:
  V=elt(*t);assert all(wt(a)==wt(t) for a in V);Z=defaultdict(int)
  for u,a in V.items():
   for v,b in elt(*u).items():Z[v]+=a*b
  assert not any(Z.values()), (p,t,Z)
  while V:
   k=min(V)
   if k not in U:
    U[k]={i:(j*pow(V[k],-1,l))%l for i,j in V.items()}
    break
   a=V[k]
   for i,j in U[k].items():
    V[i]=(V.get(i,0)-a*j)%l
    if not V[i]:del V[i]
 print(p,len(U),Counter(map(wt,H[p])),Counter(map(wt,U)))
