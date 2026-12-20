"""Exact polynomial moments and outward-rounded finite analytic error screens."""
from flint import arb,ctx
import sympy as s
ctx.prec=200
u,v,z=s.symbols('u v z')
for n in range(4):
    for i in range(n//2+1):
        f=(u**i*v**(n-i)+v**i*u**(n-i))/2
        c=s.Poly((v-u)**2*f,u,v)
        D=s.Rational(1,3)-sum(t*p*(p-1)*(p-2)/3/(p-q) for (p,q),t in c.terms() if p>=3)
        print('homogeneous',n,i,'coefficient',D)
        expected={(0,0):s.Rational(1,3),(2,0):s.Rational(1,3),(2,1):s.Rational(-2,3)}.get((n,i),0)
        assert D==expected
y=s.Symbol('y')
assert s.simplify(s.diff(y**3*s.exp(-y**2),y,3)*s.exp(y**2)/6-(1-9*y**2+8*y**4-s.Rational(4,3)*y**6))==0
a=s.Rational(34,100);b=s.Rational(15,100)
f=(1-z/a**2)**5
g=(1-z/b**2)**5
T=s.integrate(z*g*(4*s.diff(f,z)+2*z*s.diff(f,z,2)),(z,0,b*b))*42/b**4
print('local exact',T,'decimal',float(T))
pi=arb.pi();alpha=pi/24;beta=4/arb(6).sqrt()
def fmt(t):
    assert t.rel_accuracy_bits()>140
    return t.str(8,radius=False)
def profile(B):
    return arb(42)/(pi**2*arb(B)**4)
print('gains',*[fmt(profile(B)) for B in ['.15','.12']])
for n,inv in [(1,'3'),(1,'3.40'),(1,'4.29'),(100,'3.40'),(100,'4.29'),(120,'3.40'),(120,'4.29')]:
    l=arb('1.616255e-35')*arb(n).sqrt()/arb(inv)
    for ek in [-19,-22,-25]:
        k=arb(10)**ek
        print('species',n,inv,'logk',ek)
        for el in [-18,-15,-12,-6,0]:
            L=arb(10)**el;h=k/L;R=L/k;D=arb(10)**8
            # Integral bounds after integrating three times by parts
            bias=beta*pi/2*D*h**2*(1/(144*alpha**2)+(R.log()+1)*5/(12*alpha**2))
            linear=arb(10)**9*(l/k)**2
            higher=200000*(l/k)**4*R*(1+R.log()).sqrt()
            sd=linear+higher;gain=profile('.12')
            point=arb('.07')*l**2*L**3/k**5
            print('logL bias linear residual normSD RMSupper pointFloor',el,*[fmt(t) for t in [bias,linear,higher,gain*sd,bias+gain*sd,point]],'pass' if bias+gain*sd<arb('.05') else 'unresolved','tight' if gain*sd<arb('1e-12') else 'open')
