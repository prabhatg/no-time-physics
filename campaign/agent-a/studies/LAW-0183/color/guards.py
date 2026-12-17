"""Counterexamples to sign, stability and identifiability claims over reals."""
from z3 import Reals, SolverFor, Or, sat, unsat

def check(name,*props,expected=unsat):
    s=SolverFor("QF_NRA")
    s.add(*props)
    result=s.check()
    print(name,result)
    assert result==expected

a,y,b,x,z,r,c=Reals("a y b x z r c")
check("wrong angular sign",a>0,a!=1,y>0,y<=1,
      (1-a)**2*y*(1+2*a+(1-2*a)*y)<=0)
check("defect enhances",c>=1,r>0,1+r*r+2*r*c<=1)
check("dissipation fails",a>0,b>0,x!=y,
      16*x*(3*b*(x-y))*a+(3*b)*y*16*(y-x)*a<=0)
for k in range(6):
    check("extra interior fixed point %s"%k,a>0,b>0,
          302*a+24*k*b==1,302*b+24*k*a==1,
          Or((302+24*k)*a!=1,a!=b))
    check("coupling unstable %s"%k, x*x+y*y>0,
          302*(x*x+y*y)+48*k*x*y<=0)
    # eigenvalue scaled by 9, restrict to lower of the two roots
    poly=(16-z)*(48-z)-48*(16-3*k)
    check("slow root bound %s"%k,poly==0,z<=32,
          Or(z<=0,z>=16) if k else z!=0)
    check("split null %s"%k,x!=y,
          (16-3*k)*((x-a)**2+(y-b)**2)+3*k*((x-r)**2+(y-r)**2)==0,
          expected=unsat if k else sat)
