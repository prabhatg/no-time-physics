"""Constrained class and signed mixed rivals. All numbers exact."""
from z3 import Reals,SolverFor,unsat,sat,Or
d,r,b,h=Reals('d r b h')
def verify(label,expect,*assume):
    s=SolverFor('QF_NRA')
    s.add(*assume)
    result=s.check()
    print(label,result)
    assert result==expect
def eq(a,b):return a*a==b*b
def kernel(D,R,u,v):return 1-D*(2-u-v)+R*(1-u)*(1-v)
def equal(u,v):
    return eq(kernel(d,r,u,v),kernel(b,h,u,v))
def convex(D,R):
    return [R>=0,2*(D-R)>=0,1-2*D+R>=0]
def unit(x):
    return [x>=0,x<=1]
verify('edge ambiguity',sat,d==0,b==1,equal(-1,1))
verify('half edge identifies d',unsat,*unit(d),*unit(b),equal(0,1),d!=b)
verify('convex support forced when d zero',unsat,*convex(d,r),d==0,r!=0)
verify('convex diagonal hides',sat,*convex(d,r),*convex(b,h),d==b,2*d==1,r==0,2*h==1)
verify('one mixed reading suffices for convex laws',unsat,
       *convex(d,r),*convex(b,h),equal(0,1),equal(0,0),r!=h)
verify('signed support defeats original',sat,d==b,d==0,r==0,h==-1,
       kernel(d,r,0,0)==1,kernel(b,h,0,0)==0)
verify('two mixed readings do not always suffice',sat,
       4*d==3,d==b,r==0,h==1,equal(0,0),equal(-1,-1))
verify('two fail only at 3/4',unsat,
       d==b,r!=h,equal(0,0),equal(-1,-1),4*d!=3)
verify('three identify real signed stencils',unsat,
       d==b,r!=h,equal(0,0),equal(-1,-1),equal(0,-1))
# Winding costs and uncertainty for a nearly matched original.
x,y=Reals('x y')
verify('winding order and strict cost',unsat,x*x+y*y==1,x<1,2*(1-x)<=y*y)
verify('1% half-edge tolerance excludes d>=.00502',unsat,
       *unit(d),100*(1-d)*(1-d)>=99,10**5*d>=502)
verify('1% half-edge tolerance admits d=.005',sat,
       *unit(d),100*(1-d)*(1-d)>=99,200*d==1)
verify('two axial readings identify unrestricted d',unsat,
       equal(0,1),equal(-1,1),d!=b)
X,Y,A,B,C,e=Reals('X Y A B C e')
readings=[kernel(d,r,u,v)**2 for u,v in [(0,1),(-1,1),(0,0),(-1,-1),(0,-1)]]
center=[X,Y,A,B,C]
errors=[t for i,j in zip(readings,center) for t in (i-j<=e,j-i<=e)]
sd=Y-4*X+3-4*d
sr=16*A+B-8*C+5+2*Y-16*X-8*r
verify('uniform inversion error bounds',unsat,e>=0,*errors,
       Or(sd>5*e,sd< -5*e,sr>43*e,sr< -43*e))
