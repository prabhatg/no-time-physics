"""Koszul hypercohomology by commutative cubical Čech transfer."""
from census import *
from flint import fmpq as Q
import sys
from collections import defaultdict
zz=(0,)*4
rev='reverse' in sys.argv
order=[3,2,1,0] if rev else [0,1,2,3]
def bit(b,i):return (b>>i)&1
def parity(b):return (-1)**b.bit_count()
def cross(b,c):return (-1)**sum(bit(b,i)*(c%2**i).bit_count() for i in range(5))
def inc(t,i,j):return t[:i]+(j,)+t[i+1:]
@lru_cache(None)
def hom(k,t,b,w):
 # p first in chosen order, h_i, identity on remaining factors.
 fac=Q(1)
 ans=[]
 for i in order:
  start=k[i]>=0;end=k[i]<=w[i]
  if bit(b,i):
   d=t[i]+1
   coeff=parity(b%2**i)*fac/d
   ans.append(((k,inc(t,i,d),b-2**i),coeff))
   if start and not end:ans.append(((k,inc(t,i,0),b-2**i),-coeff))
   if not start and not end:
    ans.append(((k,inc(t,i,1),b-2**i),-coeff))
    fac/=d;t=inc(t,i,0)
   else:fac=0;break
  elif not (start and end) or t[i]:fac=0;break
 return ans,fac
def add(d,key,value):
 if value:
  v=d.get(key,0)+value
  if v:d[key]=v
  elif key in d:del d[key]
def flow(i):
 j=1 if i<2 else 2
 k=inc((-2,0,0,0),j,-1-2*(i%2))
 b=1+2**j
 w=tuple(2*a for a in deg[i])
 u={(k,zz,b+16):Q(1)}
 for q,c in P.items():
  hh,p=hom(sumv(q,k),zz,b,w)
  assert not p
  for k1,v in hh:add(u,k1,-v*c)
 return u
E=list(map(flow,range(4)))
def derive(u):
 out={}
 for (k,t,b),v in u.items():
  if b&16:
   for q,c in P.items():add(out,(sumv(q,k),t,b-16),-parity(b)*c*v)
  for i,p in enumerate(t):
   if p and not bit(b,i):add(out,(k,inc(t,i,p-1),b+2**i),parity(b%2**i)*v*p)
 return out
for e in E:assert not derive(e)
print('order',order,'cocycles',list(map(len,E)))
def theta(w):return sum((1<<i) for i,v in enumerate(w) if v<0)
def linewt(a,b):
 return tuple(x-2*bit(b,4) for x in wt(a))
def vecs(indices):
 for signs in product([-1,1],repeat=len(indices)):
  a=[0]*4
  for i,j in zip(indices,signs):a[i]=j
  a=tuple(a)
  ph=(sum(a)//2)%2
  for e in [0,16]:
   w=linewt(a,e)
   j,I=basis(w)
   for k in I:
    if sum(k)%2==ph:yield (a,k,theta(w)+e),j-bit(e,4)
def count(a,b):return 2*a.count(1)-bit(b,4)
def column(v):
 a,k,b=v
 # Triangular recurrence, each edge strictly raises count.
 todo=defaultdict(dict)
 todo[a,bit(b,4)][k,zz,b]=Q(1)
 image={}
 while todo:
  key=min(todo,key=lambda u:2*u[0].count(1)-u[1])
  a,eps=key;data=todo.pop(key)
  if not data:continue
  w=linewt(a,eps*16)
  active={}
  if key==(v[0],bit(v[2],4)):active=data
  else:
   for (k,t,b),val in data.items():
    hh,p=hom(k,t,b,w)
    if p:add(image,(a,k,b),val*p)
    for r,c in hh:add(active,r,-val*c)
  if eps:
   dest=todo[a,0]
   for (k,t,b),val in active.items():
    for q,c in P.items():add(dest,(sumv(k,q),t,b-16),-parity(b)*val*c)
  for i,y in enumerate(a):
   if y!=-1:continue
   out=inc(a,i,1)
   for (q,r,m),u in E[i].items():
    if bit(m,4) and eps:continue
    dest=todo[out,eps+bit(m,4)]
    for (k,t,b),val in active.items():
     if not b&m:add(dest,(sumv(q,k),sumv(t,r),m+b),cross(m,b)*val*u)
 return image
def test(I):
 vv=list(vecs(I));pos={v:i for i,(v,_) in enumerate(vv)}
 D=s.zeros(len(vv))
 for j,(v,d) in enumerate(vv):
  for q,b in column(v).items():
   assert vv[pos[q]][1]==d+1 and q[1][0]%2==v[1][0]%2
   D[pos[q],j]=s.Rational(str(b))
 assert (D*D).is_zero_matrix
 H=[]
 for par in [None,0,1]:
  X=[[i for i,(v,d) in enumerate(vv) if d==l and (par is None or v[1][0]%2==par)] for l in range(4)]
  ranks=[0]
  for i in range(3):
   M=D.extract(X[i+1],X[i])
   r=M.rank()
   for p in (10009,10039):
    if M.rows*M.cols:
     assert nmod_mat([[int(t.p)*pow(int(t.q),-1,p)%p for t in row] for row in M.tolist()],p).rank()==r
   ranks.append(r)
  ranks.append(0)
  h=[len(X[i])-ranks[i]-ranks[i+1] for i in range(4)]
  H.append(h)
  print(I,par,'dims',list(map(len,X)),'ranks',ranks[1:-1],'cohom',h,flush=True)
 assert H[0][0]==H[0][3]==0 and H[1]==H[2][::-1]
 if len(I)==2:assert H[0][1]==6
 return H[0][1]
n=sum(test(pair)*4 for pair in combinations(range(4),2))
n+=test(tuple(range(4)))
print('additional',n,'total',n+29,'after 13 pairs',n+16)
