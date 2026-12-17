from flint import arb as A,ctx
from z3 import Reals,Q,Solver,sat,unsat
def test(name,goal,*args):
    s=Solver()
    s.add(*args)
    assert s.check()==goal
    print(name,goal)
v,b,x,w,z,p,j,u,q=Reals('v b x w z p j u q')
test('turnShift',unsat,v==0,b==v*q,w*b-v*z!=0)
test('sourceSign',unsat,p>0,j<=0,v*b>0,(p-j)*v*b<=0)
test('pureShift',sat,v==1,w==2,b==v*3,z==w*3,w*b==v*z)
test('bandFlag',unsat,u>0,p>u,b<=u,q>=0,p<=q*b,q<=1)
test('coherentZero',sat,b==0,z==0,w==1,v==0,w*b-v*z==0)
test('nonzeroTurn',sat,w==1,v==0,b==5,w*b-v*z==5)
test('thermalSign',unsat,x>0,x<=Q(15,1000),24*x**2-56*x**6<=0)
test('vacuumNull',unsat,p>0,q>0,p*q==0)
for ctx.prec in (160,256):
    M=A('2.435e18'); f=(M*A('.938272')).sqrt()
    G=A(1555850); W=G**2/f; pi=A.pi()
    J=A(2)**A('.75')*(A('.75').gamma()*A('1.5').gamma()/A('2.25').gamma())
    x=A('.0055')
    # Conditional norm lower bound, uniform |current|>=5 on specified band
    lo=W/(2*pi*f)*((A('.02')**2-A('.005')**2)/2).sqrt()*5/(8*x**4*A('1.001'))
    m=A(32).sqrt()*W
    t=A('34.948')/W; depth=m**3*t/(32*pi*f*f)
    T=G*(30/(pi*pi*A('106.75')))**A('.25')
    # thermal curvature at any T <= ceiling, lower x=.005
    y=A('.015'); ell=A('1e-12')
    ratio=A(0)
    for Q0 in [60000,1512000]:
        ratio+=T**2/(4*G**4)*(30*Q0**2*y*y+24*Q0*ell*f+2*(ell*f/A('.005'))**2)/(24-56*y**4)
    assert lo>1 and depth<A('7.07e-11') and ratio<A('2e-5')
    print(ctx.prec,*[s.str(11) for s in [6*J,lo,depth,T,ratio]])
