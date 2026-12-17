from z3 import *
from fractions import Fraction as F
a,c,t,q,h,x,y,s,d,z,k,r=Reals("a c t q h x y s d z k r")
def ask(name,*args,goal=unsat):
    b=SolverFor("QF_NRA");b.set(timeout=6000);b.add(*args)
    v=b.check()
    print(name,v)
    assert v==goal

ask('common connected form',q>0,a>0,a+z>0,q*x*(a+z)==1,y*(a+z)==1,
    a-a*a*q*x!=a-a*a*y)
ask('zero bare obstruction',a==0,y>0,a-a*a*y!=0)
ask('separated measures',a>0,s>0,2*x==a*a*s*y,Or(And(x>0,y<=0),And(y>0,x<=0)))
ask('contact rival',a>0,s>0,2*x==a-a*a*s*y,d>0,d+2*x!=a-a*a*s*y,goal=sat)
ask('kinetic mismatch',a>0,h>0,z>0,h!=a,x*(a+z)==a*z,y*(h+z)==h*z,x==y)
ask('positive transfer',a>0, t>0,c>0,a*s==a*t+c,
    r*a*s==c,s*x==t,r+x!=1)
ask('spectral sum',a>0,h>0,q>0,t>0,2*h==a-a*a*t,h>=a/2)
# Pole-dominated positive controls with measured photon coupling and massive energy fixed.
# Z=c/(Q²+t), Y=aZ/(a+Z)=c/(Q²+s), so a*s=a*t+c.
for num in [F(3,2),F(199,100)]:
 for e2 in [F(1,8),F(1,4)]:
  for pct in [1,10,50]:
   R=F(pct,100)
   s=num*num
   a=(1-R)/e2
   t=s*(1-R)
   c=a*s*R
   assert 0<t<s and 1/(a+c/t)==e2
   assert c==a*a*s*(1/a-e2)
   assert 0<c/(2*s)<a/2
   for Q2 in [F(1,16),F(1,4),F(1),F(4)]:
    D=1/(Q2*(a+c/(Q2+t)))
    assert D==e2/Q2+(1/a-e2)/(Q2+s)
    assert a-a*a*Q2*D==c/(Q2+s)
   print('rational',num,e2,pct,a,t,c/2,1/a-e2)
