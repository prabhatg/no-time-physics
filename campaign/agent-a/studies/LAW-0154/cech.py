"""Ordered tensor Cech-Koszul algebra over Z. Keys = (Koszul mask, exponents, chart masks)."""
from model import *
from collections import defaultdict
pc=int.bit_count
def sign(i):return 1-2*(i%2)
def parts(e):return (e[:2],e[2:4],e[4:6],e[6:8],e[8:])
def tuples(n,d):
 if d<0:
  if d<=-n:yield from (tuple(-1-x for x in t) for t in tuples(n,-d-n))
 elif n==1:yield (d,)
 else:
  for i in range(d+1):
   for t in tuples(n-1,d-i):yield (i,)+t
def character(k,e):return (sum(e[i] for i in odd)+pc(k&5))%2
@cache
def basis(v):
 out=[]
 for k in range(16):
  d=add(v,*(neg(Q[j]) for j in range(4) if k>>j&1))
  t=sum(n-1 for n,y in zip(factors,d) if y<0)-pc(k)
  for m in product(*(tuples(n,x) for n,x in zip(factors,d))):
   e=sum(m,())
   out.append((k,e,t,character(k,e)))
 return tuple(out)
def desc(k):return ''.join(str(j+1) for j in range(4) if k>>j&1) or '0'
def inc(k,e):
 return {(k,e,m):1 for m in product(*[((1<<len(t))-1,) if max(t)<0 else tuple(1<<i for i in range(len(t))) for t in parts(e)])}
def accum(a,b,s=1):
 for u,v in b.items():
  c=a.get(u,0)+s*v
  if c:a[u]=c
  elif u in a:del a[u]
 return a
def clean(v):return {k:x for k,x in v.items() if x}
@cache
def q(m):return sum(map(pc,m))-5
@cache
def boundary(m):
 l=[];prefix=0
 for i,(a,n) in enumerate(zip(m,factors)):
  for j in range(n):
   if not a>>j&1:
    l.append((m[:i]+(a|(1<<j),)+m[i+1:],sign(prefix+pc(a%(1<<j)))))
  prefix+=pc(a)-1
 return l
def delta(v):
 out=defaultdict(int)
 for (k,e,m),c in v.items():
  for a,s in boundary(m):out[k,e,a]+=s*c
 return clean(out)
def kos(v):
 out=defaultdict(int)
 for (k,e,m),c in v.items():
  for j in range(4):
   if k>>j&1:
    b=1<<j;z=c*sign(q(m)+pc(k%b))
    for u,t in eq[j].items():out[k-b,tuple(map(int.__add__,e,u)),m]+=z*t
 return clean(out)
def D(v):return accum(delta(v),kos(v))
@cache
def local(e,m,reverse):
 negs=sum(1<<j for j,t in enumerate(e) if t<0)
 allm=(1<<len(e))-1
 if negs==allm:return None,(allm,)
 y=allm-negs;b=(1<<(y.bit_length()-1)) if reverse else y&-y
 h=(m-b,sign(pc(m%b))) if m&b and m!=b else None
 return h,tuple(1<<i for i in range(len(e))) if not negs and m==b else ()
def H(v,reverse):
 out=defaultdict(int)
 for (k,e,m),c in v.items():
  p=[];s=c
  for i,(t,a) in enumerate(zip(parts(e),m)):
   h,ip=local(t,a,reverse)
   if h:
    for prefix in product(*p):out[k,e,prefix+(h[0],)+m[i+1:]]+=s*h[1]
   if not ip:break
   p.append(ip);s*=sign(pc(a)-1)
 return clean(out)
def lift(k,e,reverse):
 v=inc(k,e);out={}
 for i in range(pc(k)+1):
  accum(out,v,sign(i))
  if i<pc(k):v=H(kos(v),reverse)
 assert not D(out),(k,e)
 return out
def primitive(w,reverse):
 out={};v=H(w,reverse)
 while v:
  accum(out,v)
  v=H(kos(v),reverse)
  v={k:-c for k,c in v.items()}
 assert D(out)==w
 return out
@cache
def merge(m,n):
 s=0;a=[];r=q(m)
 for i,j in zip(m,n):
  if 1<<(i.bit_length()-1)!=j&-j:return None
  a.append(i|j);r-=pc(i)-1;s+=r*(pc(j)-1)
 return tuple(a),sign(s)
@cache
def orient(k,l):
 return sign(sum(pc(l%(1<<j)) for j in range(4) if k>>j&1))
def cup(A,B):
 out=defaultdict(int)
 for (k,e,m),x in A.items():
  for (l,f,n),y in B.items():
   if k&l:continue
   z=merge(m,n)
   if z:
    a,s=z
    out[k|l,tuple(map(int.__add__,e,f)),a]+=s*x*y*orient(k,l)*sign(pc(k)*q(n))
 return clean(out)
def trace(v):return v.get((15,(-1,)*12,(3,3,3,3,15)),0)
def setseed(s):
 global eq
 eq=eqs(s)
