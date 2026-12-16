from model import *
from math import comb,factorial
from fractions import Fraction
for k,n in [(5,62),(6,68)]:
 lo=electron;hi=10**6*GeV
 def stress(x):return solve(lambda y:B-score(k,x,y,False)[0],1,128,135)
 g=stress(lo).union(stress(hi))
 # Row i has unit charge-squared removal moments u_i and v_i
 def part(i):
  a=A(rows0[i][0])
  r=(a,top(i,g),A(0),A(1)/3)
  return (*weights(*r),at0(*r))
 u,v,w=map(list,zip(*(part(j) for j in [0,2,4])))
 fixed=base(lo,g)[:-1]
 a,b,c,d=fixed[2]
 fixed[2]=a,b,c,A(84-n)/3
 z=sum(at0(*r) for r in fixed)
 maxx=min(n,64)
 for m in (lo,hi):
  row=(4*m*m,4*m*m+12/g,A(2*k),A(0))
  gap=z+at0(*row)-Z+(w[1]-w[0])*A(0).union(maxx)+(w[1]-w[2])*A(0).union(2)
  assert (gap>0 if m is lo else gap<0)
 u0,v0=map(sum,zip(*(weights(*r) for r in fixed)))
 D=4*hi**2;L=12/g
 u0+=2*k*L-A(0).union(2*k*D*(1+L/D).log())
 v0+=k*L*L+A(0).union(2*k*D*L)
 ux,uy,vx,vy=u[1]-u[0],u[1]-u[2],v[1]-v[0],v[1]-v[2]
 def moments(x,y):return u0+ux*x+uy*y,v0+vx*x+vy*y
 def ratio(x,y):
  a,b=moments(x,y)
  return pi*pi*b/(a*a)
 a,b=moments(A(0).union(maxx),A(0).union(2))
 assert a>0 and b>0 and vx*a-2*b*ux>0 and vy*a-2*b*uy<0
 # monotonicity for every fixed nuisance intercept, including endpoint bounds
 rmin=ratio(0,2);rmax=ratio(maxx,0)
 pr('groups '+str(k)+' min max margin/range',rmin,rmax,(1-ratio(0,0))/(rmax-rmin))
 if k==6:
  assert rmin>1
  continue
 def root(y):
  l=A(0);h=A(1)
  for _ in range(37):
   x=(l+h)/2
   r=ratio(x,y)
   if r<1:l=x
   elif r>1:h=x
   else:break
  assert ratio(l,y)<1<ratio(h,y)
  return l,h
 # monotone Riemann enclosure (also works for pointwise varying M,g)
 N=1024
 pts=[root(2*A(i)/N) for i in range(N+1)]
 area=2*A(1)/N*sum(l.union(r) for (l,_),(_,r) in zip(pts[:-1],pts[1:]))
 pr('boundary x(y=0), x(y=2), area fraction endpoints',pts[0][0].union(pts[0][1]),pts[-1][0].union(pts[-1][1]),area.lower()/122,area.upper()/122)
 # uniform volume on the full truncated hypercube slice of sum 62
 def density(n,i,d):
  return sum((-1)**j*comb(n,j)*(i-j)**d for j in range(i))
 den=density(150,62,149)
 def cdf(d):
  # 0<d<1, integrate x^63 (62-j-x)^85
  D=Fraction(d)
  v=sum((-1)**i*comb(85,i)*density(86,62,85-i)*D**(64+i)/(64+i) for i in range(86))
  return v*factorial(149)/(factorial(63)*factorial(85)*den)
 assert pts[0][0]>A('.1292') and pts[-1][1]<A('.284')
 vals=[cdf(d) for d in ['.1292','.284']]
 assert 0<vals[0]<vals[1]<Fraction(1,10**50)
 pr('uniform slice fraction lower upper',*[A(f.numerator)/f.denominator for f in vals])
