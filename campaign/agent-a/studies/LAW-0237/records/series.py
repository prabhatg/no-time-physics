"""Homogeneous dilution. Adapted from LAW-0236/bridge/series.py."""
import sympy as s
p,A,B,b=s.symbols("p A B b")
c=p/(1-2*p)
class Jet:
    def __init__(self,x):
        if isinstance(x,Jet): self.d=x.d
        else:self.d=x if isinstance(x,list) else [x,0,0,0,0]
    def __add__(self,x):return Jet([a+b for a,b in zip(self.d,Jet(x).d)])
    __radd__=__add__
    def __sub__(self,x):return self+(-Jet(x))
    def __rsub__(self,x):return -self+x
    def __neg__(self):return Jet([-a for a in self.d])
    def __mul__(self,x):
        a,b=self.d,Jet(x).d
        return Jet([sum(a[j]*b[m-j] for j in range(m+1)) for m in range(5)])
    __rmul__=__mul__
    def __pow__(self,n):
        return Jet(1) if n==0 else self*(self**(n-1))
    def coeff(self,n):
        return s.factor(self.d[n])
D=Jet([0,1,0,0,0])
u,v,F=Jet(1),Jet(1),Jet(0)
def f(y):
    t=y-1
    return 3*t+3*(1-A)*t**2+(1-2*A+B)*t**3
def g(y):
    t=y-1
    return 3*t*y**2-3*A*t**2*y+B*t**3
def equations():
    return [F*u**2*(1-2*p)-p*(f(u)+f(v)),(F-D)*u**3+g(u),F*u**2*v**2+g(v)*v-b*D*u**4]
for n in range(1,5):
    H,L,R=[eq.coeff(n) for eq in equations()]
    F.d[n]=s.factor(-H-p*(L+R))
    u.d[n]=s.factor((-L-F.d[n])/3)
    v.d[n]=s.factor((-R-F.d[n])/3)
    for eq in equations():assert eq.coeff(n)==0
    print('F coefficient',n,F.d[n])
print('d3dA',s.factor(s.diff(F.d[3],A)))
print('d4dB',s.factor(s.diff(F.d[4],B)))
q,t=s.symbols('q t')
p0=s.Rational('.0086543123993')
for n,x,sign in [(3,A,-1),(4,B,1)]:
    val=s.diff(F.d[n],x)
    assert not ({A,B}&val.free_symbols)
    coeffs=s.Poly(val.subs({p:p0,b:q+1}),q).all_coeffs()
    assert all(a*sign>0 for a in coeffs)
    print('signed derivative',n,*[float(a) for a in coeffs])
assert B not in F.d[3].free_symbols
assert F.d[2]==-2*b*p*(b-1)/3
for n in [3,4]:
    print('equal load',n,s.factor(F.d[n].subs(b,1)))
assert s.expand(f(t+1)*(1+t)-g(t+1)-t**3*((1-2*A)*(1+t)+B*t))==0
r=s.symbols('r',positive=True)
h=s.Rational(1,2)
U=3*(r-1)+3*h*(r-1)**2
J=1+2*h*(r-1)
a=(2-r*r)/r
assert s.factor(4*U+3*(a-r)*J)==0
assert s.factor(1+(a+r-2)*h-1/r)==0
print('balanced exact lapse a=(2-b²)/b')
