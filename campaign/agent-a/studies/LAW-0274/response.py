"""Two-loop projection, GeV. Separate symbolic, numerical and interval checks."""
import sympy as S
import mpmath as m
from scipy.integrate import quad
import math
from flint import arb as R,ctx
ctx.prec=180
m.mp.dps=55
k=S.symbols('k',positive=True)
l=S.atanh(k)
d=1-k*k
u=4*k*k/d
j=k*k*(1+3*d/2+3*d*d*l/(2*k))
P=2*k*S.sqrt(d)+2*d**S.Rational(3,2)*l
assert S.simplify(P.diff(k)-(1-j)*u.diff(k)*S.sqrt(d)/(2*k))==0
v=S.symbols('v')
B=d*(v/(4*(1-k*k*v*v)**2)+3*v/(8*(1-k*k*v*v))+3*S.atanh(k*v)/(8*k))
assert S.simplify(B.diff(v)-d/(1-k*k*v*v)**3)==0
assert S.simplify(4*k*k*d*B.subs(v,1)-j)==0
X=S.symbols('X')
poly=S.Poly((X-1)*(X-S.Rational(1,2))**2*(X-S.Rational(1,4))**2,X)
weights=[int(64*poly.nth(i)) for i in range(6)]
print('Symbolic bubble and primitive passed. Integer differences',weights)
def I(t,y,q):
    x=m.log(t/q);h=m.log(y/q)
    r=m.sqrt(y*(y-4*t));b=(y-r)/(2*y)
    xi=r*(2*m.log(b)**2-m.log(t/y)**2-4*m.polylog(2,b)+m.pi**2/3)
    return (-y*x*h+(y/2-t)*x*x+4*t*x+2*y*h-m.mpf('2.5')*(2*t+y)-xi/2).real
def H(t,y,q):
    f=lambda x:I(x,y,q)
    return 2*t*t*m.diff(f,t,3)+t**3*m.diff(f,t,4)
def J(u):
    d=4/(4+u)
    return u/(4+u)*(1+1.5*d+1.5*d*d*math.asinh(math.sqrt(u)/2)*math.sqrt(1+4/u))
def discrete(y,q):
    def f(z):
        return I(z,y,q)+q*(1+2*z+z*z+z*m.log(z)+2*z*z*m.log(z))
    return sum(w*f(m.mpf(2)**(-i)) for i,w in enumerate(weights))
def check():
    for r in ['.001','.1','1','3.99','4.01','40','10000']:
        y=m.mpf(r);t=m.mpf(1)
        h=H(t,y,1);ds=discrete(y,1)
        h2=quad(lambda x:2*(1-J(float(y)*x/(1-x))),0,1,epsabs=1.e-12,epsrel=1.e-12)[0]
        assert abs(h-h2)<1e-10 and abs(H(t,y,37)-h)<1e-40
        assert abs(discrete(y,37)-ds)<1e-40
        print('numeric r H six-point',r,m.nstr(h,10),m.nstr(ds,10))
check()
def interval(r,n=8192):
    # K ds integrates to x^2/(2-x) in x=s/(1+s)
    low=R(0);hi=R(0);old=R(2);last=R(0)
    for i in range(1,n+1):
        x=R(i)/n
        if i==n:b=R(0)
        else:
            u=r*x/(1-x);k=(u/(4+u)).sqrt();d=4/(4+u)
            b=d+d*d*k.atanh()/k
        T=x*x/(2-x)
        low+=(T-last)*b
        hi+=(T-last)*old
        old=b;last=T
    return 2*low,2*hi
pi=R.pi();B=16*pi**2;R0=R('19817.32');P0=R('3.8501188721e19')
c=4*12*R('.1')*3/4/B**2
def out(tag,*xs):print(tag,*(x.str(10) for x in xs))
rate=c*8/R0
assert rate*4160**2>1
out('Arb critical product, top/R, coeff',1/rate.sqrt(),R(173)**4/B/R0,c)
for r in [R('.01'),R(1),R(4),R(40),(R(280)/30)**2,R(10000)]:
    lo,hi=interval(r)
    assert lo>2/(3*(2+r)) and hi<4
    out('r F/m² lower upper',r,lo,hi)
x=R(30000)**2;y=R(280000)**2
lo,hi=interval(y/x)
out('fixed lower upper GeV4, /R, /P, eps=1e-8 error bound /lo',c*x*y*lo,c*x*y*hi,c*x*y*lo/R0,c*x*y*lo/P0,16*R(2).log()*R('1e-4')*x/(y*lo))
# Lower kernel 4/(4+rs), r=a/x² evaluated at the simultaneous minima.
x=R('91.19')**2;a=R(1649677)**2;r=a/x**2
s=S.symbols('s')
# partial fractions avoiding any numerical tail
k0=S.symbols('h')
expr=S.apart((4/(s+2)**2-1/(s+1)**2)/(s+k0),s)
print('partial fractions',expr)
h=4/r
def integral(b):return (R(b)/h).log()/(b-h)**2-1/(b*(b-h))
floor=8*c*x*x*(4*integral(2)-integral(1))/R0
out('universal projected response lower /R, r',floor,r)
assert floor>2
