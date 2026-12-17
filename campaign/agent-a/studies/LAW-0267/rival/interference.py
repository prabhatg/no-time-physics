"""Dimensionless pulse coordinates s=t/T, q=kT, spacings L/T."""
from flint import arb as A,ctx
from sympy import symbols, Rational, Poly, diff
ctx.prec=215
pi=A.pi()
def show(name,*args):print(name,*[A(x).str(12) for x in args])
s=symbols("s")
def integral(f):
    return sum(x/(n+1) for (n,),x in Poly(f,s).terms())
def arb(x):return A(int(x.p))/int(x.q)
h=s**6*(1-s)**6
h=h/(2*integral(h))
v=diff(h,s)+h*h
j0=integral(v)
j2=integral(v**2)
j4=integral(diff(v,s)**2+2*v**3)
assert integral(h)==Rational(1,2)
assert j0==integral(h*h)
assert j2==integral(diff(h,s)**2+h**4)
assert j4==integral(diff(h,s,2)**2+10*h**2*diff(h,s)**2+2*h**6)
print("single h",h)
print("single J0 J2 J4",j0,j2,j4)
show("double M0 M2 M4",pi*arb(j0),pi*arb(j2)/4,pi*arb(j4)/16)
H=A(1)/2
weight=H.sinh()**2*H.cosh()**2
assert weight>0 and H.sinh()**2<(2-H.cosh())**2 and H.cosh()<2
show("mass of Fourier measure",weight)
eps=A(1)/200
q0=pi/32
q=q0*(1+eps)
phase_a=q+pi*eps
phase_b=q+3*pi*eps/2
assert 0<phase_a<phase_b<pi/2
a=4*weight*q.cos()**2*phase_a.cos()**2
b=4*weight*phase_b.sin()**2
show("lower n32 upper n48 lower ratio",a,b,a/b)
show("lower p32 upper p48",a/(1+a),b/(1+b))
assert a>10*b
assert a/(1+a)>10*b/(1+b)
assert (4*weight-(2*H).sinh()**2).contains(0)
def lo(L):return 3*weight/(4*(L+1)**4)
def hi(L):return 3*weight/(4*(L-3)**4)
for L in (32,48):show("L lower upper interference",L,lo(L),hi(L))
norm=2*pi**2
lower=(lo(32)-hi(48))/norm
upper=(hi(32)-lo(48))/norm
assert 0<lower<upper
show("lower upper T^4 energy density difference",lower,upper)
band=(q**4-(q0*(1-eps))**4)/(4*norm)
show("lower T^4 band energy density difference",band*(a-b))
