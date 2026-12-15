"""Planar horizon slab, active-port entropy and phase tests."""
from math import pi, sqrt, acosh, exp, gamma, factorial, erf
from scipy.integrate import quad
from flint import arb as A, ctx
import z3

def integral(T,n,span,tol):
    # Integrate first over lag u for fixed squared proper separation y.
    def outer(y):
        v=pi*y**2/24
        if y==0 or v>740:
            return 0.
        def I(X):
            if y>=X**2:return 0.
            h=sqrt(X**2-y)
            J=(X*h*(2*X**2-y)-y**2*acosh(X/sqrt(y)))/8
            return (X*h**3/3-J)/T**4
        r=I(2*T)-2*I(T) if span else I(T)
        return 2*pi*exp(-v)*v**n/factorial(n)*r
    hi=(2*T if span else T)**2
    return quad(outer,0,hi,points=[x for x in [1,2,4,8,16,24,T*T] if x<hi],
                epsrel=tol,epsabs=tol,limit=300)[0]

print("T molecules per area, pre N0..N3/T^4, straddling N0..N3/T^4")
for T in [2,4,8,16,32,64]:
    z=pi*T**4/3
    vals=[]
    for span in (False,True):
        for n in range(4):
            v=integral(T,n,span,2e-12)
            assert abs(v-integral(T,n,span,1e-9))<1e-8
            vals.append(v)
            cap=pi*sqrt(6)*gamma(n+.5)/gamma(.5)/factorial(n)/6*(14 if span else 1)
            if T>=32:print("asymptotic",T,span,n,"relative error %.7f"%abs(v/cap-1),"PASS" if abs(v/cap-1)<.01 else "FAIL")
    a=sqrt(3)/10*(erf(sqrt(z))-2*sqrt(z/pi)*exp(-z))
    print(T,*('%.9f'%v for v in [a]+vals))
print("pre asymptotic coefficients",*('%.9f'%(pi*sqrt(6)*gamma(n+.5)/gamma(.5)/factorial(n)/6) for n in range(4)))
ctx.prec=200
target=20*A.pi()/A(3).sqrt()
def g(x):return (1+x).log()+x*(1+1/x).log()
lo,hi=A(1),A(10**9)
for _ in range(131):
    m=(lo+hi)/2
    if 2*g(m)<target:lo=m
    else:
        assert 2*g(m)>target
        hi=m
assert 2*g(lo)<target<2*g(hi)
c=4/A(6).sqrt()
def line(label,*xs):print(label,*[x.str(12) for x in xs])
line("entropy target and minimum Schmidt rank real threshold",target,target.exp())
for name,n in [('screen',1/A('.4104523756').expm1()),('target',lo.union(hi))]:
    z=(1+1/n).log()
    line(name+" n, z, S, E/T per side",n,z,2*g(n),2*n*z)
    for desc,u in [('relative',n),('fresh',n/2)]:
        vis=1/(1+2*u*(1+u)*(1-c.cos()))
        line(desc+" phase factor, visibility, negative log visibility",1+2*u,vis,-vis.log())
        assert vis<1
line("1% tolerance S caps relative and fresh",2*g(A(1)/200),2*g(A(1)/100))
assert 2*g(A(1)/100)<A(12)/100
assert A.pi()>3 and A(3).sqrt()<2
x,y,v,u,w,b,a=z3.Reals("x y v u w b a")
def check(name,*conds,ok=False):
    s=z3.SolverFor('QF_NRA')
    s.add(*conds)
    r=s.check()
    print(name,r)
    assert r==(z3.sat if ok else z3.unsat)
check("conditional relative exact slope",x>=0,y>=0,x+y+1==1,z3.Or(x>0,y>0))
check("fresh exact slope",x>=0,y>=0,x+y+2==2,x>0)
check("fresh tolerance",x>=0,y>=0,100*(2+x+y)<=202,100*(x+y)>2)
check("relative tolerance",x>=0,y>=0,100*(1+x+y)<=101,100*(x+y)>1)
check("thermal visibility",x>0,y<1,(1+2*x*(1+x)*(1-y))*v==1,z3.Or(v<=0,v>=1))
check("first layer moment with positive entropy",16*x+8*y+6*v+5*u==0,x>=0,y>=0,v>=0,u>=0,x+y+v+u>0)
check("uniform occupation rescales",x>0,1+2*x<=1)
check("sum mode loophole",x>0,y==0,1+y==1,ok=True)
