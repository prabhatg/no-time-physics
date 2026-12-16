from dressed import *
from ast import literal_eval
def endpoints(x):
 return [int((x.lower()*10**12).floor().unique_fmpz()),int((x.upper()*10**12).ceil().unique_fmpz())]
data={}
for row in open('real.log'):
 _,M,t,L=row.split(maxsplit=3)
 data[int(M),int(t)]=[A(a).union(A(b))/10**14 for a,b in literal_eval('['+L.replace(') (','),(')+']')]
import pole
from order.model import T,L as arm,vis,bounds,price,clock
q0=e2;new=4*pi/A('137.036')
scale=new/q0
out('static old new max ratio',q0*65/16,new*65/16,new*17/4,scale)
assert new*17/4<A('.99')*q0*65/16
for U,tab in moments(2):
 if U!=20:continue
 for tag in (150,199):
  pole.e2=new
  m=Model(tag,2,U)
  J=[scale*(a+b+c/16) for a,b,c in zip(tab[tag,1],data[2,tag],data[1,tag])]
  y,d,c=m.solve()
  out('free',m.rest,m.d.real,width(y)[1]/(2-m.m))
  x,d=case(m,J,A(0))
  R=1/d;M,G=width(x)
  out('common',M-m.m,G,G/(2-m.m),R.real,R.imag,abs(m.free*R-1))
  assert G/(2-m.m)<A('.01') and abs(d*R-1)<A('.01')
  for p in (5,6,8):
   E,g=width(x,p)
   assert (E*g).overlaps(M*G)
   out('P '+str(p),E,g,M/E)
   if p==5:
    def tail(x):
     p=(-x).exp()
     for h in [x*A('.0475'),-x*A('.0475')]:
      u=p.union(p*(-h).exp())
      yield (-((p*(-h).expm1())**2/(2*u*(1-u)))).exp()
    assert abs((M/E)*(m.n+p*p).sqrt()/m.m-1)<A('.0001')
    c=list(tail(G*T))+list(tail(g*T))
    z=p*arm;dec=1-(-g*T).exp()
    f=[1-dec*(1-w) for w in bounds(vis(z),vis(z*11/10),vis(z*9/10))]
    for a in (c,f):
     for k in range(40):
      b=sum(v**(2**k) for v in a)
      if b<A('.1'):
       out('sufficient N '+str(2**k),b);break
     else:assert False
pole.e2=q0
for j in (2,4):
 for tag in [198,199]:
  m=Model(tag,j)
  x,d,c=m.solve()
  out('depth '+str(tag)+' '+str(j),m.free,c,width(x)[1]/(2-m.m))
