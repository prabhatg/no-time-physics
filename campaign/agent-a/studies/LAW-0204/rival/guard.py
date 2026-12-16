"""Exact controls independent of the wave data."""
from fractions import Fraction as F
from math import comb
from z3 import Reals,Solver,Or,unsat,sat
def check(name,conditions,answer=unsat):
    z=Solver(); z.add(*conditions)
    t=z.check()
    print(name,t)
    assert t==answer
x,y,a,b,t=Reals("x y a b t")
check("pair five-error bound",[x>=-1,x<=1,y>=-1,y<=1,Or(y-4*x>5,y-4*x< -5)])
check("interior X feasibility",[t>0,t<1,y+a<=1,x+a*t>=-1,x+t*(1-y)<-1])
check("split changes p squared",[(x+1)**2+(x-1)**2!=2*x*x+2])
check("ratio linearization",[x>0,99*x<=100*y,100*y<=101*x,Or(100*(y/x)<99,100*(y/x)>101)])
p,r,u,v=Reals("p r u v")
check("joint facet real exclusion",[u<=10100,100*v>=99*u,100*y<=101*x,
      p==u-4*x+30000,r==v-4*y+30000,101*p-100*r>50200])
check("joint facet real construction",[p>=0,p<=500,r>=0,r<=300,
      101*p-100*r<=50200,4*x==40100-p,4*y==39999-r,
      Or(x<9900,x>10100,y<9900,y>10100,100*y>101*x,100*y<99*x)])
check("same shear gate, failed joint witness",[p==500,r==2,101*p-100*r>50200],sat)
# n=5 finite difference on equally spaced Q values 0,t,...,5t.
w=[(-1)**(5-i)*comb(5,i) for i in range(6)]
assert [sum(c*i**j for i,c in enumerate(w)) for j in range(6)]==[0,0,0,0,0,120]
# Q²/(s+Q) at Q=i*t. Clear denominators and check the sign identity.
import sympy as sp
s,t=sp.symbols("s t", positive=True)
p=sp.prod(s+i*t for i in range(6))
expr=sum(c*(i*t)**2/(s+i*t) for i,c in enumerate(w))
assert sp.cancel(p*expr+120*s*s*t**5)==0
print("exact fifth difference",w,"numerator -120 s^2 t^5")
# Feynman moments ∫_0^1 t^(2r)(1−t²)^n dt. Compare recursion with explicit expansion.
for r in (0,1):
    m=F(1,2*r+1)
    for n in range(1,28):
        m*=F(2*n,2*n+2*r+1)
        assert m==sum(F((-1)**j*comb(n,j),2*j+2*r+1) for j in range(n+1))
print("exact moments 54/54")
