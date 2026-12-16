from z3 import *
def chk(msg,*args,want=unsat):
    z=SolverFor("QF_NRA");z.add(*args)
    v=z.check();print(msg,v)
    assert v==want
u,v,w,x,y,z,q,h=Reals("u v w x y z q h")
chk("degree budget",q>=1,h>=1,y>=0,x>=h*q**3, x<=y*q**3,y<h)
chk("mean gap",q>=1,v>=0,4*q*q*(1-u)>1,v*v<=u,8*q*q*(1-v)<1)
chk("phase amplitude",x>=-1,x<=1,Or(And(x>=0,2*x*x>1+x),And(x<0,0>1+x)))
chk("reproject",x>=0,y>=0,z>=0,y<=x,x+y>=z,z*z>4*x*x)
chk("phase read",19*(2-2*x)<=4,19*x<17)
chk("early columns",q>0,h>0,20*h<=1,u>=0,19*u<=20*q,19*(q+h*u)>20*q)
chk("diffusive",x>=1,4*x*(2*x+2)**2>4*(x+1)*(2*x+1)**2)
chk("small tail",x>=0,y>=0,600*x<1,600*y<1,3*(x+y)>=RealVal('.01'))
chk("query lower",q>=1,h>=0,u>=0,x>=0,u<=448*q*q*h,x<=u*q**3,x>448*q**5*h)
chk("separable density control",x>0,x<1,1-x*x<=0)
chk("cost ratio",19*x>=17,y>=RealVal('0.9'),x*x*y/4<=RealVal('.17'))
chk("relative mean square",x>0,y>=x,v>0,z>=0,v>=1,y<=2*v*x,y/x>2*v)
