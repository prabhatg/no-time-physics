"""Real countermodel searches after restriction to the 17-1 family."""
from z3 import Reals, SolverFor, Or, sat, unsat
def test(name,eq,want):
    s=SolverFor('QF_NRA')
    s.add(*eq)
    r=s.check()
    print(name,r)
    assert r==want
x,y,v,r,p,q,t,u,n=Reals('x y v r X0 Y0 b01 b10 nu')
open_set=[x*y*v*r!=0]
rows=[-2*u*x*y,4*t*x*x,-10*q*y*y,2*p*x*y,
      2*q*x*y-3*t*u*y+3*n*y,2*x*(p*q+9*t*u)-18*n*x,
      24*q*x*y+2*y*(-2*p*q+3*t*u)+18*n*y]
test('forbidden velocities',open_set+[w==0 for w in rows]+[Or(*[a!=0 for a in (p,q,t,u,n)])],unsat)
test('lost open set',[x==0,y==1,u==1,p==0,q==0,t==0,n==0]+[w==0 for w in rows],sat)
test('omitted row 22',open_set+[w==0 for i,w in enumerate(rows) if i!=3]+[p!=0],sat)
a,b,c,d,e,f,h=Reals('a b c d e f h')
eq=93*a-96*b+72*c-80*d+336*e+717*f
base=[d==3*e,eq==0]
test('failure of reduction',base+[24*c!=-31*a+32*b-32*e-239*f],unsat)
test('second h12',base+[eq+72*(h-c)==0,c!=h],unsat)
test('omit transverse quartic',[a==0,b==0,d==0,e==0,f==0,c==1,eq!=0],sat)
