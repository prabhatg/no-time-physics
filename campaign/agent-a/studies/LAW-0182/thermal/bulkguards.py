from z3 import Reals, SolverFor, sat, unsat
def test(tag,status,*conditions):
    q=SolverFor("QF_NRA")
    q.add(*conditions)
    assert q.check()==status
    print(tag,status)
x,y,b,r,k,c,h,z,u,v,t,w=Reals('x y b r k c h z u v t w')
pole=[k>0,r>0,b>0,c>0,x>0,x<b,(c-k*x)*(b-x)==x*r]
test('positive measure pole',sat,*pole,x==1,b==2,c==2,r==1,k==1)
test('below local',unsat,*pole,k*x>=c)
test('term increasing',unsat,0<x,x<y,y<b,x*(b-y)>=y*(b-x))
test('derivative strictly positive',unsat,b>x,x>0,k>0,r>0,(z-k)*(b-x)**2==r*b,z<=k)
# trace at fixed frequency before summing. x = sin^2 omega, y = cos omega,
# r = sin^2 ky + sin^2 kz, u = A-cosh E, v = v1.v2 = -u^2 - 2(r+x)
test('Wilson trace',unsat,x+y*y==1,v==-u*u-2*(x+r),
     -(u*u+v)*x-4*u*x*y+(u*u-v-2*x)*y*y!=2*(r+(x-u*y)**2))
test('spectral weight',unsat,r>=0,r+(x-u*y)**2<0)
# h,t,w are inverse cubic speeds. The integrated amplitude is linear.
test('mixture witness',sat,2*h==t+w,t==1,729*w==1000,t<h,h<w)
test('amplitude match inside',unsat,2*h==t+w,t<w,h>=w)
