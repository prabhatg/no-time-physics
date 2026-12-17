from order.model import *
from flint import acb
def ball(lo,hi):return A(lo).union(A(hi))/10**12
def clock(y):
 # Taylor's theorem for D(q||p). Uniform quadratic lower bound.
 p=(-y).exp()
 for f in (1,-1):
  h=y*f*475/10000
  q=p*(-h).exp()
  r=p.union(q)
  D=(p*(-h).expm1())**2/(2*r*(1-r))
  assert D>0
  yield (-D).exp()
for s in open('coupled.log'):
 if not s.startswith('ticks'):continue
 t,j,i,z,l,h,a,b,*_=map(int,s.split()[1:])
 if (j,i,z)!=(2,1,0):continue
 G=ball(a,b);m=A(t)/100
 M=m+ball(l,h)
 # Im sqrt via product, avoiding the ratio of independent interval copies
 for row in open('order/model.log').readlines()[1:9]:
  v,q,_,n,_,k,*_=row.split()
  if int(v)!=t:continue
  p=m if q=='m' else A(q)
  E=(acb(M,-G/2)**2+p*p).sqrt().real
  d=M/E
  assert abs(d/dil(m,p)-1)<A('.0001')
  err=list(clock(G*T))+list(clock(G*d*T))
  x=p*L
  dec=1-(-G*d*T).exp()
  loose=[1-dec+dec*b for b in bounds(vis(x),vis(x*11/10),vis(x*9/10))]
  arm=[1-dec*(1-b) for b in bounds(vis(x),vis(x*11/10),vis(x*9/10))]
  def upper(terms,n):
   return int((sum(a**int(n) for a in terms)*10**9).upper().ceil().unique_fmpz())
  print(t,q,n,k,upper(err,n),upper(arm,k),upper(err,2*int(n)),upper(arm,2*int(k)),upper(loose,k))
