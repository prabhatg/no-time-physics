import sympy as s
import z3 as z
from flint import arb as A,ctx
from math import factorial
ctx.prec=256
def emit(label,*x):
    print(label,*[i.str(11) if isinstance(i,A) else i for i in x])
T,c,t,r,rho=s.symbols("T c t r rho",positive=True)
pi=s.pi
J=lambda x:s.integrate(s.integrate(4*pi*r**2*x,(r,0,t)),(t,0,T))
past=pi*(t*t-r*r)**2/24
future=pi*(T-t)**4/3
v=pi*T**4/3
v2=(8*pi)**2*T**8/s.factorial(8)
assert s.simplify(J(1)-v)==0
assert s.simplify(J(past)-v2)==0
assert s.simplify(J(future)-v2)==0
shared=s.expand(J((past+future)**2))
print("shared volume",shared)
assert s.simplify(J((1+c*(past+future))**2)-v-4*c*v2-c**2*shared)==0
for n in range(6):
    V=lambda i,X:(8*pi)**i*X**(4*i)/s.factorial(4*i)
    assert s.simplify(J(V(n,T-t))-V(n+1,T))==0
    assert s.simplify(J((t**2-r**2)**n)-4*pi*T**(2*n+4)/(2*n+4)*sum((-1)**i*s.binomial(n,i)/(3+2*i) for i in range(n+1)))==0
sv=s.cancel(shared/pi**3/T**12)
def f(x):
    x=x.sqrt().sqrt()
    return (x.cosh()+x.cos())/2
pi=A.pi()
for k in (1,2):
    T=A(k)
    F=f(8*pi*T**4)
    v=pi*T**4/3
    v2=pi**2*T**8/630
    shared=A(int(sv.p))/int(sv.q)*pi**3*T**12
    # Unit mass, positive magnitude of interior kernel times 8π.
    n=20
    a=[A(-1)**j/4**j/factorial(j)/factorial(j+1) for j in range(n+1)]
    moments=[v]
    for j in range(2*n):
        moments.append(moments[-1]*T**2*(j+1)/(j+A('2.5'))*(j+2)/(j+3))
    err=A(1)/factorial(n+1)/factorial(n+2)
    m1=sum(a[i]*moments[i] for i in range(n+1))+A(0,err*v)
    m2=sum(a[i]*a[j]*moments[i+j] for i in range(n+1) for j in range(n+1))+A(0,3*err*v)
    assert m1>0 and m2>0 and m2*v>m1*m1
    emit("T, F, mean unit mass, var times density, relative var times density",k,F,-m1/(8*pi),m2/(8*pi)**2,m2/m1**2)
    for rho in (A(1)/10,A(1),A(10),A(100)):
        var=(v+4*v2+shared)/rho+v2/rho**2
        ratio=f(8*pi*T**4/rho)-1
        assert var<F**2*ratio
        shots=(200000*ratio).ceil()
        emit("rho, var1, var2, variance cap/F², independent shots",rho,v/rho,var,ratio,shots)
p,m=z.Reals("p m")
q=z.Solver()
q.add(p>0,p<1,m>0,m/p<=m)
assert q.check()==z.unsat
print("inverse-visibility correction without added variance unsat")
