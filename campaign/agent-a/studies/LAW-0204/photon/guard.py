from fractions import Fraction as F
import sympy as sy
import z3 as z

X=[F(2)**i for i in range(-1,4)]
S=[64,0,84,0,2]
D=[0,64,0,11,0]
C=[s-2*d for s,d in zip(S,D)]
Y=[s*(1-6*xi)+d for s,d,xi in zip(S,D,[F(23,96),0,F(131,504),0,F(1,6)])]

def exact():
    for c,n in [(C,0),(C,1),(C,2),(Y,0),(Y,1)]:
        assert sum(i*x**n for i,x in zip(c,X))==0
    assert sum((i-1)*c*x*x for i,(c,x) in enumerate(zip(C,X)))==0
    assert sum((i-1)*c*x for i,(c,x) in enumerate(zip(Y,X)))==8
    b,v,S0,D0,u=sy.symbols('b v S D u')
    W=S0*(1-2*v)**2+8*D0*v*(1-v)
    Wg=S0*(1-2*v)**2+D0*(1-2*(1-2*v)**2)
    pol=sy.integrate(W,(v,(1-b)/2,(1+b)/2))
    assert sy.expand(3*pol-S0*b**3-2*D0*b*(3-b*b))==0
    magnetic=sy.series(S0*(1-u/sy.sinh(u))+2*D0*(u*sy.coth(u)-1),u,0,4).removeO().coeff(u,2)
    assert sy.expand(2*magnetic-sy.integrate(W,(v,0,1)))==0
    shear=sy.integrate(v*(1-v)*Wg,(v,0,1))
    assert sy.expand(shear-(S0+3*D0)/30)==0
    assert magnetic.subs({S0:sum(S),D0:sum(D)})==75
    assert magnetic.subs({S0:0,D0:0})==0
    assert shear.subs({S0:sum(S),D0:sum(D)})==F(25,2)
    print('exact tower, cut, magnetic, shear moments checked')
    # 2D_left D_right - D_mid(D_left + D_right) for the two orders of two atoms
    x,y,d=sy.symbols('x y d')
    expr=2/(x-d)/(y+d)+2/(y-d)/(x+d)-(1/(x-d)+1/(x+d))/y-(1/(y-d)+1/(y+d))/x
    assert sy.cancel(expr*x*y*(x*x-d*d)*(y*y-d*d)-2*d*d*(x-y)**2)==0
    assert sy.cancel((1/(x-d)+1/(x+d)-2/x)*x*(x*x-d*d)-2*d*d)==0
    print('exact reciprocal propagator concavity kernel checked')

def smt():
    def exclude(name,*args):
        sl=z.Solver()
        sl.add(*args)
        assert sl.check()==z.unsat, name
        print(name,'unsat')
    s,t,q,w,r,a,x,y,d=z.Reals('s t q w r a x y d')
    exclude('filled-cut violation',s>0,t>0,q>0,w>=0,r>=0,w<=r,
            w*(t*(s+q)-s*(t+q)) > z.If(s<=t,r,0)*q*(t-s))
    exclude('positive photon implies nonconcave inverse atom pair',x>d,y>d,d>0,
            z.Or(x*y*(x*x-d*d)*(y*y-d*d)<=0,2*d*d*(x-y)*(x-y)<0))
    exclude('Maxwell slope cancels curvature',a*(q-d)+a*(q+d)-2*a*q!=0)
    exclude('any charged matter without magnetic log',s>=0,t>=0,s+t>0,s+4*t<=0)
    exclude('zero flat count with different unit-charge magnetic/shear ratio',
            s>=0,t>=0,s==2*t,5*(s+4*t)!=6*(s+3*t))

if __name__=='__main__':
    exact()
    smt()
