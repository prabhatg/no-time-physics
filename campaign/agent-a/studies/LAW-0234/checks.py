from z3 import *
def test(name,*expr,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*expr)
    out=s.check()
    print(name,out)
    assert out==want
a,b,x,y,z,t,c,d,u,v=Reals('a b x y z t c d u v')
test('one positive scale',a>0,d>0,x>0,y>0,d+b*x-a*x*x==0,d+b*y-a*y*y==0,x!=y)
test('hidden sign at long wavelength',a>0,b>0,d>0,x>0,a*x<=b,d+b*x-a*x*x<=0)
test('alias on first derivative',u==1,v==1,d==4,x==2,d+6*u*v*v*x-4*u*v*x*x==0,want=sat)
test('unique reconstruction with two probes',a*z+b*t==0,c*z+d*t==0,a*d!=b*c,Or(z!=0,t!=0))
test('free shear survives',a==1,b==-1,z==0,a+b==z,want=sat)
test('bare dS transplant fails',x==1,y==1,d==6,x>0,y>0,2*x>y,3*y-6*x+d>0,want=sat)
test('positive kinetic directions',a>0,b>0,c>0,Or(x!=0,y!=0),a*x*x+b*y*y+c*(u*x+v*y)**2<=0)
test('empty branch bound',x==3*u*(1-u),4*x>3)
test('slope at positive pressure',x>0,y>=0,z>1,3*y==x*(1-z))
test('two opposite rays',x+y!=x+z,2*x+2*y==2*x+2*z)
