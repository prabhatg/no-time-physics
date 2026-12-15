"""Independent rational checks over real unknowns."""
from z3 import *
def check(name,*bad,expect=unsat):
    s=SolverFor("QF_NRA")
    s.add(*bad)
    s.set(timeout=10000)
    out=s.check()
    print(name,out)
    assert out==expect

x,y,t,w,z,r,p,i,c,H,J,C,u,v=Reals('x y t w z r p i c H J C u v')
check("score tangent", y**3+t*y*y*x*(y-x)-y*x*x-(2+t*y)*x*x*(y-x)!=(x-y)**2*(2*x+y+t*x*y))
check("strict bias",x>0,y>0,x!=y,t>=0,w>0,w*(x-y)**2*(2*x+y+t*x*y)<=0)
check("normalized derivative",y*(-t*c*c*C*C+y*C*c*c*(t*H+J))!=C*c*c*(y*y*J+t*y*(y*H-C)))
check("trial clears",y>0,(y/2)**2*(2*y)**2-8*(y/2)**3!=y**3*(y-1))
check("trial sign",0<y,y<1,y**3*(y-1)>=0)
check("protect",0<=y,y<Q(1,200),2*y>=Q(1,100))
check("Yukawa decomposition",(x+4)**2-x*(x+4)-4*x!=16)
check("self cancellation",2*(z*r*r-2*p+i*r**3)-2*z*r*r!=2*i*r**3-4*p)
check("sensitivity",(x+y)**2-x*x!=y*(2*x+y))
check("thermal wrap", (u+v)**2-u*u-v*v!=2*u*v)
check("wrap exceeds at midpoint",u==v,u>0,2*u*v!=u*u+v*v)
# Equal normalized weights at one time, energies 1 and 1.01
check("unresolved rival",y==Q(201,200),H==(1+Q(100,101))/2,J==(1+Q(10000,10201))/2,
      t==10,c==1,x==c*c*(y*y*J+t*y*(y*H-1)),x>1,x<Q(101,100)**2,expect=sat)
