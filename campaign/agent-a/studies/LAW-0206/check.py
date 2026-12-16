from z3 import *
from sympy import symbols, simplify, diff, exp, sin, cos, integrate, Rational as R
q,r,a,h,u,v,t,x,y,z,w=Reals('q r a h u v t x y z w')
def test(name,*constraints,choice=unsat):
 s=SolverFor('QF_NRA');s.add(*constraints)
 assert s.check()==choice,name
 print(name,choice)
test('positive spectral row',w>0,t>0,q>=0,r>=0,(q+t)*(r+t)*a==w,a<=0)
test('measured mass contraction',q*a+h==v,r*a+h==u,q!=r,Or((r-q)*a!=u-v,(r-q)*h!=r*v-q*u))
test('drop mass',h>0,q*a+h==v,q*a==v)
test('diagonal ambiguity',q>0,a>0,h>0,a!=u,u>0,v>0,q*a+h==q*u+v,choice=sat)
test('high threshold invisible below band',t>x,t>0,x>0,q>0,w>0,(t+q)*a==w,a>1,choice=sat)
test('visibility ambiguity',0<x,x<y,y<1,0<w,w<1,w*y==x,choice=sat)
test('two contrast exclusion',w>0,x*w==q,y*w==r,x*r!=y*q)
test('passivity',x>0,w>0,x*w<=0)
test('single-shot race inverse',x>0,y>0,x!=y,x*(1+y)==y*(1+x))
test('invariant cone scale',x>0,w*x==1,t>0,q>0,y==t*w*w,z==x*q,y*z*z!=t*q*q)
test('common count rescaling',x>0,y>0,t>0,x*w==1,q==y*x*x*x*x,r==t*w*w*w*w,r*q!=t*y)
test('divided kernel tail',x>0,q>=0,r>=0,x**2>(x+q)*(x+r))
test('transverse vertex free',q>0,w>0,y==x+w*q*q,y!=x,choice=sat)
Q,T,X,L,m,c,d,z=symbols('Q T X L m c d z',positive=True)
def ok(f):assert simplify(f)==0,f
F=((X-T)/(X+Q))**R(5,2)/(T+Q)
ok(diff(F,X)-R(5,2)*(X-T)**R(3,2)/(X+Q)**R(7,2))
ok(diff(diff(F,X),Q)+R(35,4)*(X-T)**R(3,2)/(X+Q)**R(9,2))
ok(diff(-exp(-m*L)/L,L)-(1+m*L)*exp(-m*L)/L**2)
ok(integrate((1-c*c)*cos(c*z)*R(3,4),(c,-1,1))-3*(sin(z)-z*cos(z))/z**3)
print('exact primitive, mixed kernel, force and dipole pattern')
ok(diff(-(1+2*m*L)*exp(-2*m*L)/(4*L**4),L)-exp(-2*m*L)*(1+m*L)**2/L**5)
# energy on shell via stationary inverse and tensor variation
K,P,S=symbols('K P S')
ok((K-S)*P+(S-P)*K-(K-P)*S)
print('exact plane stress primitive')
