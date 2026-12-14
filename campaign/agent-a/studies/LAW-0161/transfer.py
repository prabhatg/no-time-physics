"""Cech contraction for the invariant transgression on the bicubic."""
from bench import M,orbit,mul,shape,deg
from geometry import w
import itertools as it,sys
from collections import defaultdict
from functools import lru_cache
from flint import nmod_mat
chars=[(1,0),(0,1),(1,1),(2,1)]
reps=[m for m in M(2,2) if deg(m)[1]==0 and min(orbit(m))==m]
def exp(m):return tuple(m.count(i) for i in range(6))
def form(r,d):
 return {(i,3+(i+d)%3):pow(z,r*i%3,p) for i in range(3)}
def pairing(k):
 r,d=chars[k];f,g=form(r,d),form(-r,-d)
 return [sum(c*t for m,c in f.items() for n,t in g.items() if mul(m,n)==h)%p for h in reps]
def dual(tri):
 B=nmod_mat([pairing(k) for k in tri],p)
 ker,dim=B.nullspace()
 assert dim==1
 weights=[int(ker[j,0]) for j in range(4)]
 pivot=next(x for x in weights if x)
 weights=[x*pow(pivot,-1,p)%p for x in weights]
 return {exp(u):t for m,t in zip(reps,weights) for u in orbit(m)}
def degree(i):return -1 if i<2 else (0 if i<8 else 1)
def seq(tri,t):
 arrows=[[] for _ in range(10)]
 for n,k in enumerate(tri):
  r,d=chars[k];f,g=form(r,d),form(-r,-d)
  i=2+2*n
  for j,h in enumerate([(1,0),(0,1),(1,t)][n]):
   if h:
    arrows[j]+=[(i,h,g),(i+1,-h,f)]
    arrows[i].append((8+j,h,f))
    arrows[i+1].append((8+j,h,g))
 return arrows
def maps(tri,t,P):
 arrows=seq(tri,t)
 @lru_cache(None)
 def edges(i,j,k):
  r=degree(i);s=degree(j)
  terms=[(b,j,k,c,f) for b,c,f in arrows[i]]+[(i,b,k,(-1 if r else 1)*c,f) for b,c,f in arrows[j]]
  if k:terms.append((i,j,0,(-1 if (r+s)%2 else 1),P))
  out=[]
  for h,l,n,c,f in terms:
   if h==l and degree(h):continue
   if h>l:
    if degree(h) and degree(l):c=-c
    h,l=l,h
   for m,y in f.items():out.append((h,l,n,exp(m),c*y%p))
  return out
 return edges
@lru_cache(None)
def patch(e,mask,back):
 N=sum(1<<i for i,t in enumerate(e) if t<0)
 assert mask&N==N
 if N==7:return [],[7]
 choices=[i for i in range(3) if not (N>>i)&1]
 b=1<<choices[-1 if back else 0]
 h=[] if mask==b or not (mask&b) else [(mask-b,(-1)**((mask&(b-1)).bit_count()))]
 return h,([1,2,4] if N==0 and mask==b else [])
def contract(D,order):
 R=defaultdict(int)
 for (i,j,k,e,x,y),t in D.items():
  h,u=patch(e[:3],x,order)
  for a,c in h:R[i,j,k,e,a,y]+=c*t
  if u:
   g,_=patch(e[3:],y,order)
   for a in u:
    for b,c in g:R[i,j,k,e,a,b]+=t*c
 return clean(R)
def clean(R):return {j:t%p for j,t in R.items() if t%p}
def delta(D):
 R=defaultdict(int)
 for (i,j,k,e,x,y),t in D.items():
  for a in [1,2,4]:
   if not a&x:R[i,j,k,e,x+a,y]+=t*(-1)**((x&(a-1)).bit_count())
   if not a&y:R[i,j,k,e,x,y+a]+=t*(-1)**(x.bit_count()-1+(y&(a-1)).bit_count())
 return clean(R)
def horizontal(D,edges):
 R=defaultdict(int)
 for (i,j,k,e,x,y),a in D.items():
  for h,l,n,m,b in edges(i,j,k):
   f=tuple(r+s for r,s in zip(e,m))
   R[h,l,n,f,x,y]+=a*b
 return clean(R)
def run(tri,t,order=0,P=None,verify=True):
 phi=dual(tri)
 D={(0,1,-1,tuple(-1-b for b in e),7,7):h for e,h in phi.items() if h}
 edges=maps(tri,t,shape(w) if P is None else P)
 lens=[]
 for level in range(5):
  R=horizontal(D,edges)
  lens.append(len(R))
  if verify:
   assert not delta(R) and not horizontal(R,edges)
  if level==4:break
  D=contract(R,order)
  if verify:assert delta(D)==R
 assert all(i==8 and j==9 and k==0 and min(e)>=0 for i,j,k,e,x,y in R)
 total=sum(phi.get(e,0)*h for (i,j,k,e,x,y),h in R.items() if x==1 and y==1)%p
 return total,lens
def init(prime):
 global p,z
 p=prime;z=next(i for i in range(2,p) if pow(i,3,p)==1)
if __name__=='__main__':
 for prime in [10009,10039]:
  init(prime)
  print(p,'cube root',z,'orbits',reps,'products',[pairing(i) for i in range(4)],flush=True)
  for tri in it.combinations(range(4),3):
   u,l=run(tri,1)
   v,m=run(tri,1,1)
   print(p,tri,'two chart orders',u,v,'sizes',l,m,flush=True)
   assert u==v
