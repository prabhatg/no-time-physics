from z3 import SolverFor,Reals,RealVal as R,unsat,sat
import sympy as s
import numpy as np
from scipy.integrate import quad
q,w,l,x,y,z,t,p,u,v,a,b,d,c,k,r=Reals('q w l x y z t p u v a b d c k r')
def test(name,*args,ok=unsat):
 m=SolverFor('QF_NRA');m.add(*args);m.set(timeout=6000)
 result=m.check();print(name,result)
 assert result==ok
test('boost length',q>=1,q<=2,x>=-1,x<=1,w>=0,4*w*w==4*q*q+x,w>3)
test('Jacobian high',q>=1,w>0,w<=3,3*q*q<w)
test('ratio',x>0,x<=6*y,z>=y/9,54*z<x)
test('metric floor',x>0,x<=54*y,y<=64*z,3456*z<x)
test('frequency gap',w>=0,q>=0,d>=0,d*d==(w-q)**2,(w+q)**2>2*(w*w+q*q))
test('timelike',q>=0,w>=q,w*w+q*q>2*w*w)
test('spacelike',q>=w,w>=0,(w*w+q*q)*q>2*q**3)
test('integrable bound',x>=0,x**3>(1+x)**4)
test('bare pressure drift',3*p==r-4*x,p==-r,r!=x)
test('sign of compensator',x>r,r-x>=0)
test('tidal spectrum gain',x>=0,(x+4)*4<x+16)
test('high frequency bound',x>=0,(x+4)*4>4*(x+16))
test('causal receipt',x<0,p<0,x+p>=0)
test('positive square',y<0,y==(x-r*t)**2)
test('Penning sum',a+b==k,2*a*b==z+2*x,a*a+b*b+z-x!=k*k-3*x)
test('neutral CM',x+y==0,(x+y)**2>0)
test('relative heat',a>0,b>0,(a+b)*(a*x*x+b*y*y)<(a*x+b*y)**2)
test('color bound',x>0,x<R('.01'),y>0, y*(1+x*x)==1, y<R('.9999'))
test('spectral ceiling',x>R('6.42e-10'),y>=R('.05'),x*y<=R('3.2e-11'))
test('emission freedom',x==1,y==R('1e-10'),z==1,x==z,y<x,ok=sat)
test('zero direct clock',x==0,y==0,x-y!=0)
test('axis mixture',a==1,b==0,a+2*b==1,a!=R('.30396'),ok=sat)
# Exact homogeneity and angular moment certificates
x,v=s.symbols('x v',real=True)
assert s.integrate(x**2/(1+x)**4,(x,0,s.oo))==s.Rational(1,3)
assert s.integrate((1-v*v)*s.cos(x*v)*s.Rational(3,4),(v,-1,1)).subs(x,s.pi).simplify()==3/s.pi**2
assert s.integrate((1+v*v)*s.cos(x*v)*s.Rational(3,8),(v,-1,1)).subs(x,s.pi).simplify()==-3/(2*s.pi**2)
# Cone Fourier check. Direct time integration vs elementary moments
def j(y):
 if y==0:return 1,.5
 z=1j*y
 return np.expm1(z)/z,(np.exp(z)-np.expm1(z)/z)/z
for a,b in [(0.5,1),(2,0),(5,5),(17,17.001),(43,12),(81,81),(300,301)]:
 plus=j(b+a);minus=j(b-a)
 exact=6/a**3*((plus[0]-minus[0])/1j-a*(plus[1]+minus[1]))
 def kern(u):return np.exp(1j*b*u)*12/a**3*(np.sin(a*u)-a*u*np.cos(a*u))
 num=quad(kern,0,1,complex_func=True,limit=400,epsabs=1e-13)[0]
 scaled=abs(exact)*(1+a)**2*(1+abs(b-a))
 print(a,b,'scaled |kernel| %.8g'%scaled)
 assert abs(exact-num)<1e-12 and scaled<=192
print('integral and kernel checks OK')
