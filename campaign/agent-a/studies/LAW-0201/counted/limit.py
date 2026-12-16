from z3 import *
from fractions import Fraction as F
from mesh import overlap
from math import prod
import csv
def test(label,*terms):
 s=SolverFor('QF_NRA');s.add(*terms);assert s.check()==unsat
 print(label,'unsat')
a,b,c,d,h,k,m,n,r,t,v,w,x,y,z=Reals('a b c d h k m n r t v w x y z')
test('cell derivatives',m>0,n==m*r,h==3*m*r,h!=3*n)
test('cancellation',r+t==0,Or(m*(r+t)!=0,3*m*(r+t)!=0))
test('loss',m>=3,n==m*(m+1),2*(9*n-(2*m+1)**2)<9*n)
test('sum squares induction',m>=1,6*x==m*(m+1)*(2*m+1),6*(x+(m+1)**2)!=(m+1)*(m+2)*(2*m+3))
test('tail',d>0,n>0,t>0,a>=n*t**4/(4*d),b>=-n*t**4/(8*d),a+b<n*t**4/(8*d))
test('ratio',h>0,m>0,n>0,t>0,d>0,2*m*h<=1,x>=n*t**4/(8*d),y<=24*n*t*t,2*x*z==y*h,z>48*d/(m*t*t))
test('mesh bound',m>=3,2*m*(m+1)<(m+1)**2)
test('defect constant',m>=3,n==m*(m+1),m*m*n<=0)
for t in [1,2,4]:
 d=1+10*t*t
 rho=F(d-1,d)
 z=8192
 assert 8*d*d*z*rho**(z//2)<t**4 and (z+4)*rho**2<z
 for m in range(3,70):
  y,d0=overlap(m,m+1,0)
  assert F(int((y*y).sum()),d0*d0)==F(2*m+1,3*m*(m+1))
 print('tail holds for all z>=8192 step four, inverse pitch',t)
s=list(csv.DictReader(open('all.csv')))
assert len(s)==42 and all(int(r['Bhi'])<0<int(r['Alo']) for r in s)
assert [tuple(int(z[k]) for k in ['m','z','shift','t']) for z in s if z['pass']=='1']==[(3,8,1,2)]
print('opposite signs 42 of 42, magnitude 1 of 42')
