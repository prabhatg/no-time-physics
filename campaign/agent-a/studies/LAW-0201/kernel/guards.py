from z3 import *
from fractions import Fraction as F
def test(label,expr,result=unsat):
 q=SolverFor('QF_NRA');q.add(*expr)
 v=q.check();assert v==result
 print(label,v)
a,b,c,d,e,f,g,h,i,j,k,m,n,x,y,z,r,t,u,w=Reals('a b c d e f g h i j k m n x y z r t u w')
test('finite gravity and separate Dirac',[a>0,b>0,c==3*a,d==b,3*a-c>=3*b-d])
test('finite charge and derivative scalar',[a>0,b==a,c==a,d>0,5*e==3*d,7*f==5*e,a-2*b+c>=d-2*e+f])
test('Mellin factor',[(2*j+1)*(2*j+3)-6*(2*j+3)+15!=4*j*(j-1)])
test('separate measures',[u>0,y==3*x,2*u*d==3*(x-y),y+u*d!=0])
test('equal positive mass control',[x>0,x<=1,Or(3*x-x**3<0,x-2*x**3+x**5<0)])
test('positive electric finite G contact',[m>0,n>0,g>0,c>0,t>0,c*n*m==2*t*t,n*m*g==t,c!=2*t*g])
test('nonminimal rival',[m>0,n>0,g>0,c>0,t>0,c*n*m==2*t*t,6*x==1,(1-4*x)*n*m*g==t,c!=2*t*g],sat)
test('first Dirac turnover',[a>0,b>a,c>0,m>=1,(1+1/(2*a)-m*(1+a)/(a+c))<=(1+1/(2*b)-m*(1+b)/(b+c)),c>=1])
test('PV Abel sum',[a==0,b==0,t>0,t==x*a-b])
test('gravity mean bound',[a>=b,b>0,n>0,r>0,t>0,r*n*a==t,4*t*t==n*b*x,4*t*r>x])
test('pure collective comparator',[a>0,b>0,a>b,x>0,3*x>a],sat)
test('null collective control',[a==0,b==0,c==0,a-2*b+c!=0])
# d/dz of B and displacement of subthreshold roots
test('Stieltjes sign',[x<y,x+1>0,u>=1,b>0,b/(u+x)<=b/(u+y)])
test('pole speed',[x>=0,y>0,z>0,y*y==z*z+x,y*y-z*z!=x])
test('static charge divergence',[x>0,y>0,z>0,x*y==1,x*z==1,y!=z])
