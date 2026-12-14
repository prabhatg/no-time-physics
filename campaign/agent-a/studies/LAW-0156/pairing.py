"""Exact character quotient on the bicubic. Orbit covectors over Q[zeta_3]."""
from itertools import product
from functools import cache
from sympy import QQ,sqrt
from sympy.polys.matrices import DomainMatrix
import csv,hashlib
K=QQ.algebraic_field((-1+sqrt(-3))/2)
one=K.one;zero=K.zero; z=K.unit
assert z*z+z+1==zero
def phase(n):return (one,z,z*z)[n%3]
def pair(q):
 a,b=([QQ.zero]*2+q.to_list())[-2:]
 return (str(b),str(a))
def dm(rows):return DomainMatrix(rows,(len(rows),len(rows[0])),K)
def add(u,v):return tuple(a+b for a,b in zip(u,v))
def plus(u,v):return tuple((a+b)%3 for a,b in zip(u,v))
def opp(u):return tuple(-x%3 for x in u)
@cache
def tern(n):return [(n-j,j-k,k) for j in range(n+1) for k in range(j+1)]
@cache
def mons(a,b):return [x+y for x,y in product(tern(a),tern(b))]
def shift(e):return e[2:3]+e[:2]+e[5:]+e[3:5]
@cache
def orbit(e):return (e,shift(e),shift(shift(e)))
@cache
def norm(e):return max(orbit(e))
def weight(e):return (e[1]-e[2]-e[4]+e[5])%3
chars=list(product(range(3),repeat=2))
def project(e,h):
 r=norm(e)
 if weight(e)!=h[1] or (shift(e)==e and h[0]):return r,zero
 return r,phase(h[0]*orbit(r).index(e))
def reps(d,h):return [e for e in mons(d,d) if e==norm(e) and project(e,h)[1]]
Pbasis=reps(3,(0,0))
assert len(Pbasis)==12
def polynomial(v):
 assert len(v)==len(Pbasis)
 return {f:a for e,a in zip(Pbasis,v) for f in orbit(e) if a}
def mono(text):
 return tuple(text.count(c) for c in 'xyzuvw') # x0,x1,x2,y0,y1,y2
def monad(v):
 a,b,*w=v
 for left,first,second,co in [(True,'u','xuu yuv zuw zvv yww xvw',a),(False,'x','xxu xyv xzw yzu zzv yyw',b)]:
  f={mono(first):co}
  g={mono(m):c for m,c in zip(second.split(),w[:6]) if c}
  w=w[6:]
  assert all(weight(e)==0 for e in g)
  yield left,f,g  # only one column per rotation orbit
special=(1,1,0,0,0,1,2,1,1,1,1,1,2,2)
shape=(-3,2,6,8,4,9,2,4,-11,1,-9,-7)
cyclic=(-2,-1,0,0,0,-1,-1,2,0,1,-2,-2,1,2)
def randomP(seed):return tuple(1+hashlib.sha256(f'{seed}/{i}'.encode()).digest()[0]%37 for i in range(12))
def space(k,h):return [(i,e) for i in range(k+1) for e in reps(k+i,h)]
def relations(k,h,v):
 I={t:i for i,t in enumerate(space(k,h))}
 rows=[]
 for left,f,g in monad(v):
  for i in range(k):
   d=k-1+i
   for m in mons(d+int(left),d+int(not left)):
    if weight(m)!=h[1]:continue
    row=[zero]*len(I)
    for j,p in enumerate((f,g)):
     for e,a in p.items():
      r,c=project(add(e,m),h)
      if c:row[I[i+j,r]]+=c*a
    rows.append(row)
 return dm(rows)
@cache
def family(v,h):
 M=relations(1,h,v)
 piv=M.rref()[1]
 assert len(piv)==2
 return [s for i,s in enumerate(space(1,h)) if i not in piv]
@cache
def dual(v,h):
 M=relations(2,h,v)
 N=M.nullspace()
 assert (M*N.transpose()).is_zero_matrix
 return [dict(zip(space(2,h),[x/next(t for t in r if t) for x in r])) for r in N.to_list()]
def hypersurface(h,q,p):
 out=[]
 for i in (1,2):
  for m in reps(i-1,h):
   val=zero
   for e,x in p.items():
    r,c=project(add(m,e),h)
    if c:val+=q[i,r]*c*x
   out.append(val)
 return out
def restriction(v,h,p):
 D=dual(v,h)
 R=dm([hypersurface(h,q,p) for q in D])
 return len(D)-R.rank()
@cache
def tensor(v,g,h):
 t=plus(g,h);q,=dual(v,t)
 def entry(X,Y):
  i,u=X;j,w=Y
  total=zero
  for k,m in enumerate(orbit(w)):
   a,c=project(add(u,m),t)
   if c:total+=phase(-k*h[0])*c*q[i+j,a]
  return total/K(3)
 return dm([[entry(x,y) for y in family(v,h)] for x in family(v,g)])
def sectors(h,t):
 return dict(Q=t,u=plus(opp(t),opp(h)),d=plus(h,opp(t)),L=(0,0),e=h,N=opp(h))
blocks='Qu Qd Le LN QQ QL ue ud'.split()
def yuk(v,h,t):
 s=sectors(h,t)
 result={}
 for a,b in blocks:
  l,r=opp(s[a]),opp(s[b])
  M=tensor(v,l,r)
  assert M==tensor(v,r,l).transpose()
  result[a+b]=M
 return result
def check():
 for n,v in [('cyclic',cyclic),('special',special)]:
  print(n,'ambient H2',[len(dual(v,h)) for h in chars])
  print(n,'H1(V)',[len(family(v,h)) for h in chars])
  for s in (156,15607):
   print(n,s,[restriction(v,h,polynomial(randomP(s))) for h in chars])
 P=polynomial(shape)
 print('P indices',Pbasis)
 print('P spectrum',[restriction(special,h,P) for h in chars])
 ranks=[tensor(special,h,plus(t,opp(h))).rank() for h in chars for t in chars[1:]]
 assert ranks==[3]*72
 print('72 ordered ambient products with nonzero output character have rank 3')
 A=yuk(special,(2,0),(2,1))
 for key,M in A.items():print(key,M.rank(),pair(M.det()))
if __name__=='__main__':check()
