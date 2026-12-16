from z3 import *
import sympy as s
def check(label,ok,*args):
 z=SolverFor("QF_NRA");z.add(*args)
 out=z.check()
 print(label,out)
 assert out==ok
 if out==sat: print(z.model())
t,x,q,b,a,r,u,v,h,w,l=Reals('t x q b a r u v h w l')
check('positive cut',unsat,b>0,b<=1,u>=0,v>=0,u+v>0,u*b**5+v*b**3*(5-2*b*b)<=0)
check('positive log per unitary norm',unsat,u*u+v*v>0,r>=0,-(u*u+v*v+r)>=0)
check('pair subtraction',unsat,16*q*q*(t+q)-4*q*q*(t+4*q)!=12*t*q*q)
check('strict monotone kernel',unsat,x>q,q>0,t>0,x*x*(t+q)*(t+4*q)<=q*q*(t+x)*(t+4*x))
check('gap bound',unsat,t>=x,x>0,q>0,(t+q)*(t+4*q)<(x+q)*(x+4*q))
check('minimax lower',unsat,u+a>=-h,v+4*a<=h,v-4*u>5*h)
check('minimax attainable',unsat,5*a==-(u+v),Or(5*(u+a)!=4*u-v,5*(v+4*a)!=v-4*u))
check('local rival',sat,q==1/4,r>0,r==1,r+12*q*q*h==0)
check('changed G',sat,r==1,x>0,x<1,r*x<1/20)
check('KL finite drop',unsat,q>0,t>=0,(2*q+t)*(q+t)<=0)
check('independent smearing',sat,l>0,w>0,l!=w,l**4>=1,w**4>=1)
check('off shell ambiguity',unsat,2*u==x+q,2*(x*x+q*q-2*u*u)!=(x-q)**2)
z,B,T=s.symbols('z B T')
for f,g in [(z**2,B**5),(1-2*z**2,B**3*(5-2*B**2))]:
 assert s.expand(s.integrate(f*(B**2-z**2)/4,(z,0,B))-g/30)==0
p=1-9*z+8*z*(z+1)-s.Rational(4,3)*z*(z+1)*(z+2)
assert s.expand(p+(2*z-1)*(z-1)*(2*z-3)/3)==0
assert [p.subs(z,k/2) for k in [s.Integer(1),s.Integer(2),s.Integer(3)]]==[0]*3
c=s.pi/24
for a,target in [(1,1),(s.Rational(3,2),-s.sqrt(6)/4)]:
 j=2*a-2
 m=4*s.pi/(2**(2*j+1)*s.factorial(j)*s.factorial(j+1))*s.gamma(a)*p.diff(z).subs(z,a)/(16*c**a)
 assert s.simplify(m-target)==0
print('exact scalar and Dirac cut integrals, BD Mellin zeros, contact and unit residue OK')
