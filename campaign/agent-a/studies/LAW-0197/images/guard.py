from z3 import *
from fractions import Fraction as F
a,b,c,h,v,u,d,x,y,t,s,r,p,g,k = Reals('a b c h v u d x y t s r p g k')
def check(name,*claims):
 z=SolverFor('QF_NRA')
 z.set(timeout=20000)
 z.add(*claims)
 status=z.check()
 print(name,status)
 assert status==unsat
check('domain majorant', a>=Q(1,5),b>=Q(38,100),c>=Q(4,100),300000*a*b*c<=3*16*18)
check('square root',a*a-b*b>=Q(15,100),a>=0,a<=Q(38,100))
check('complex angular bound',a>Q(3,10),b>Q(-1,20),c>Q(-1,20),a+b+c<=Q(1,5))
check('rest mass subtraction',(x-a+t)-(y+t)!=x-y-a)
check('kinematic monotonicity',x>y,y>0,a>0,b>0,a*a==4+x*x,b*b==4+y*y,x*x*b*b<=y*y*a*a)
check('secant cancellation',d>0,g>0,k!=0,d*g*x==c*(g-d),g-d==k*s,d*g*x!=c*k*s)
check('photon identity', d>0,d==2+c,1-c==2*x,9-3*d!=6*x)
check('even leading term', x==v*u,(1+x)*v*v+(1-x)*v*v!=2*v*v)
# w''=2h, x=v*u. Expand denominators and average both axial signs.
plus=-2*v*h*u*(1-v*u)-v*v*h*u*u
minus=2*v*h*u*(1+v*u)-v*v*h*u*u
check('reflected recoil first derivative',plus*(1+v*u)**2+minus*(1-v*u)**2!=-2*h*v*v*u*u*(3-v*v*u*u))
check('rest leading numerator',u*u<=1,h*h*u*u*(1-u*u)>h*h/4)
rho=F(113,100)
assert (rho-1/rho)/4<F(1,16) and (rho+1/rho-2)/4<F(1,16)
assert F(12*300000,1)/(rho**687*(rho-1))<F(1,10**13)
assert F(1,5040)/ (1-F(36,100*8*9))<F(1,4500)
assert F(5,112)/(1-F(45,100)**2)<F(1,15)
print('exact Bernstein, sinc and asinhc inequalities')
check('capped cost',x>=0,y>=0,t>=0,t<=x+y,If(t>2,2,t)>If(x>2,2,x)+If(y>2,2,y))
check('two charge support',v>0,x+y+t>=2,p>=v*(x-1),g>=v*(y-1),r>v*t,p+g+r<=0)
