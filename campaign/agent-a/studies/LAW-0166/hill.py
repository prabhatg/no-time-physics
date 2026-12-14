"""Finite-age hilltop comparison in the dust + constant test background."""
from boxes import Q,Box,root,pi
def roundout(x):
 s=10**28
 return Box(Q(x.lo*s//1,s),Q(-(-x.hi*s//1),s))
def sqrt(x):return Box(root(x.lo,2).lo,root(x.hi,2).hi)
def logsmall(x):
 assert 1<=x<=2
 u=(x-1)/(x+1)
 v=2*sum(u**(2*j+1)/(2*j+1) for j in range(35))
 return roundout(Box(v,v+2*u**71/(71*(1-u*u))))
ln2=logsmall(Q(2))
def ln1(x):
 assert x>0
 k=0
 while x>=2:k+=1;x/=2
 while x<1:k-=1;x*=2
 return k*ln2+logsmall(x)
def ln(x):
 a=roundout(x)
 return Box(ln1(a.lo).lo,ln1(a.hi).hi)
ln10=ln1(Q(10))
def exp(x):
 y=roundout(x/1024)
 assert 0<y.lo<=y.hi<1
 a=b=Box(1)
 for j in range(1,31):
  b=b*y/j
  a+=b
 a=roundout(a+Box(0,b.hi/30))
 for _ in range(10):a=roundout(a*a)
 return a
L=root(Q('.7'),2)
y=ln((1+L)/(1-L))/2
s=root(Q(7,3),2)
print('reference y, age H0 t',y.show(),(2*y/(3*L)).show())
def growth(f,b):
 k=sqrt(1+4*b/(3*f*f))
 a=exp(k*y)
 return (a-1/a)/(2*k*s)
def lg(x):return ln(x)/ln10
# Include the outward rounded diagonal from wgc/test.log
for f in [Box('.005'),Box('.004757339','.004757340'),Box(1)]:
 for b in [1,Q(1,2)]:
  G=growth(f,Box(b))
  print('f, B/rho, log10 G, abs eta at height',f.show(9),b,lg(G).show(7),(b/(f*f)).show(5))
  for d in [Q('.1'),Q('.01')]:
   g=growth(f,Box(b*(1-d*d/6)))
   cap=Box(d/G.hi,d/g.lo)
   print('stay within',d,'log10 threshold',(-lg(1/cap)).show(7))
   if d==Q('.01') and f.hi<=Q('.005'):
    ceiling=cap*2*pi*f*Q('2.435e27')
    print('spectator log10 Hinf/eV ceiling',(-lg(1/ceiling)).show(5))
    assert ceiling.hi<Q('1e-33')
# Backreacting comparison. Rest at recombination. Use a conservative
# lower solution starting at .02 and an upper one starting at the bang.
for f in [Box('.005'),Box('.004757339','.004757340')]:
 for b in [Q(1),Q(1,2)]:
  d=Q('.01')
  low=Box(b*(1-d*d/6)/(1+Q('.00009')/(Q('.3')*Q('.02'))))
  high=Box(b/(1-Q('.7')*b*d*d/2))
  k=sqrt(1+4*low/(3*f*f))
  si=root(Q(7,3)*Q('.02')**3,2)
  ci=sqrt(1+si*si)
  z=exp(k*(y-ln(si+ci)))
  lower=(si*(z+1/z)+ci*(z-1/z)/k)/(2*s)
  upper=growth(f,high)
  print('dynamic log10 cuts sufficient/necessary',f.show(9),b,
        (-lg(upper/d)).show(6),(-lg(lower/d)).show(6))
