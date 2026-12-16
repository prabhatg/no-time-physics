from z3 import *
from itertools import product
from fractions import Fraction as F
def test(label,*terms,expected=unsat):
 q=SolverFor('QF_NRA')
 q.add(*terms)
 assert q.check()==expected
 print(label,expected)
a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h i j k m n p q r s t u v w x y z')
test('perimeter',a>0,b>0,(a*x)*(b*y)*c==(a*z)*(b*w)*d,x*y*c!=z*w*d)
test('finite spectator',x>0,y>0,(x-y)**2-y*y!=x*x,expected=sat)
test('path following',x!=0,x*x+y*y-2*x*y==0,x!=y)
test('longitudinal',p>0,t>=0,m>=0,(p+t)*(p+m)<p*(p+t+m))
test('G maximum',g>=0,g<F(26,100),6*h==6*g-1,2*h>=g)
test('tail maximum',x>=0,x<=12,m>=0,(12+m)*x>12*(x+m))
test('three sites',p<=h,q<=h,2*h<g,r>=0,3*g+2*(r-p-q)<=g)
test('large l2',g>0,m>=0,(12+m)*g<4,n>=5,n<=(12+m)*g)
test('curl',x*x<4,(x+4)**2<4)
test('curl norm',4*(a*a+b*b+c*c+d*d)<(a+b+c+d)**2)
test('temporal tilt',m>=0,e>0,x>0,x+1/x==2+m*e**2,(6+(x+1/x)/e**2)!=6+2/e**2+m)
test('bare response',a>0,b>a,x>0,(x+a)/(x+b)>=1)
test('reference alone',a>0,p>=0,x>=0,a+p+x-a<p)
test('step limit',r>=0,r<1,q>=1-2*r,q<=1,q<=0,r<F(1,2))
# Fourier projection weights, normalized spectral mixtures.
test('ratio bounds',q>0,h>=0,h<1,1-h<=q,q<=1,1-h<=r,r<=1,Or(q/r<1-h,(1-h)*q/r>1))
# Probe a charge not constrained to integer flux.
test('fractional escape',g>0,h>=0,2*h<g,2*(g+h)/4<g,expected=sat)
for steps in [product(range(8),repeat=2)]:
 turns=0
 for u,v in steps:
  if max(u,v)>=6 or u//2==v//2:continue
  turns+=1
  def edge(x,i):
   y=x.copy()
   y[i//2]+=(-1)**i
   return y,(min(tuple(x),tuple(y)),i//2)
  def route(u,v):
   y,a=edge([0]*3,u);z,b=edge(y,v)
   return z,{a,b}
  x,A=route(u,v);y,B=route(v,u)
  assert x==y and len(A|B)==4
 assert turns==24
print('24 ordered spatial turns, 12 squares')
# Positive edge fraction f at zero momentum, ratios measured at T and 2T.
x,y,a,b=Reals("x y a b")
test('visible edge',p>0,q>0,f>0,x>0,y>0,r>0,
     p<=x,q>=f*y,p>=r*q,r*f*y>x)
test('common mass response',a>b,b>0,v>0,(v+a)/(v+b)<=1)
test('zero mass subtraction',x>0,y>0,x+y-x!=y)
test('massive neighbor via variance',x>0,y>=x*x,1-y/(x*x)>0)
