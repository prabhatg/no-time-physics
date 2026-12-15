from z3 import *
x,y,t,u,v,w,z=Reals('x y t u v w z')
def check(label,*constraints,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*constraints)
    assert s.check()==expect,label
    print(label,expect)
check('square root error',y>=x,y>=-x,x*x>t,t>0,Abs(x*y)<=t)
check('bare split null',x==0,y>=0,z!=0,4*x*y>=z*z)
check('noise completion',x>=0,y>=0,t>0,u>=0,v>=0,4*u*t>=v*v,u*x*x+t*y*y-v*x*y<0)
check('twin correction',x!=0,y==0,4*y*t>=x*x)
check('commutator projection',u==x-y,v==y,w==x,u+v!=w)
check('diamond endpoint', (x-y)+(y-t)-(x-u)-(u-t)!=0)
check('comoving echo',u*u==Q(1,2),u>0,x>0,t*(1-u)==x,y*(1+u)==x,t+y!=4*x)
check('clock gamma',x>0,x*x==2,y==Q(29,25),t==Q(29,100),y!=4*t)
check('clock length recovery',v>0,v*v==Q(1,2),x>0,t>0,u>0,
      t==2*x,u==4*x*v,u*u!=2*t*t)
check('uncalibrated pitch',x>0,y>0,t>1,x/t*(t*y)==x*y,expect=sat)
# Two scalar records agree on the speed and rest gap but have no fixed moving energy law.
check('missing shift',x>0,x*x==2,y>0,t==y/2,u==y/x,t!=u,expect=sat)
