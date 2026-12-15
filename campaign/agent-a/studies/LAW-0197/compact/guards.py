"""Scalar checks for the analytical reductions. No unknown is accepted."""
from z3 import Reals, SolverFor, unsat, Or
x,y,a,b,c,d,p,q,n,j,u,v=Reals('x y a b c d p q n j u v')
def test(name,*claims):
 s=SolverFor('QF_NRA')
 s.set(timeout=4000)
 s.add(*claims)
 result=s.check()
 print(name,result)
 assert result==unsat
test('first ratio',22*(8*2*2+8*2+1)>27*(8*2*2+4*2))
test('squared envelope',j>=2,(8*j*j+4*j)**2*(j+1)>j*(8*j*j+8*j+1)**2)
r=8*j*j+4*j
t=r+4*j+1
rr=8*(j+1)**2+4*(j+1)
tt=rr+4*(j+1)+1
test('upper recurrence',j>=2,((4*j+6)*r-(j+1)*t)*tt>(3*j+6)*r*rr)
test('cosh tail',j>=1,(2*j+1)*(2*j+2)<12)
test('Fourier sign',n>=1,x>0,n*x<x)
test('positive real part',x>0,0<=a,a<1,y>=-a*x,x+y<=0)
test('accretive inverse norm',0<=a,a<1,x>=0,(1-a)*x*x<=x,x*(1-a)>1)
test('determinant factor',x>=0,(1+x*x)**2<1)
test('flow per layer',n>=0,n*(n+1)>=(n+1)*(n+2))
test('uniform incoming',n>=1,x+y+a==n,b*n*(n+1)==2,
     c*(n+1)*(n+2)==2,b*(x+y+a)!=c*(n+2))
test('uniform outgoing',x+y+a==n,x+1+y+1+a+1!=n+3)
test('edge square',x>=0,y>=x,x*x>x*y)
test('telescoping energy',n>=0,x*(n+1)*(n+2)==4,
     y*(n+1)==4,a*(n+2)==4,x!=y-a)
test('Gram norm by square', (x+y)**2>2*(x*x+y*y))
test('Cauchy step',n>0,n*a>=b*b,(n+1)*(a+x*x)<(b+x)**2)
test('positive sum obstruction',n>0,p>0,x>0,n*p>=1,y>=p,x<=a,a>0,x>n*a*y)
test('window matrix',0<=x,x<1,Or(1-x*x<=0,(1-x*x)*(1+x*x)<0))
test('odd response',0<x,x<1,y>0,y*(1-x)<=0)
test('calibration',x>0,2*x*(1-1/2)!=x)
test('shell asymptotic',n>=1,x>0,y*(2*n+1)*(4*n+1)==4*n*n*x,
     Or(2*y>=x,n*(x-2*y)>x))
test('exponential tail test',0<=x,x<1,0<=y,y<=x,0<=a,a*y*y>a*x*x)
