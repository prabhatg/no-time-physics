"""Frame change, static harmonic, conversion extrema and direct pole checks."""
import sympy as s
from flint import arb as A,ctx
ctx.prec=176
x,y,z,E,u=s.symbols('x y z E u',real=True)
q=x*x+y*y+z*z
R=s.sqrt(q)
f=s.Matrix([s.I*E+x,s.I*E-x,y+z,y-z])/s.sqrt(2)
def null(a):
    return s.rem(a.expand(),E**2-q,E).expand()
H=3*(x*x+y*y)*(x*x+z*z)*(y*y+z*z)
assert null(sum(v**6 for v in f)-H)==0
assert null(sum(v**2 for v in f))==0
print('null sixth moment',s.factor(H))
# Symbol 2W. At p0=0 take directional derivatives along tangential projections.
F=sum((v.subs(E,0)/R)**4 for v in f)
J=sum((v.subs(E,0)/R)**6 for v in f)
K=0
for a in f:
    w=a.subs(E,0)
    L=sum(s.diff(w,i)**2 for i in (x,y,z))
    t=w/R
    K+=-(105*t**4-90*L*t**2+9*L**2)/72+(-945*t**6+1575*L*t**4-675*L**2*t**2+45*L**3)/180
def derivative(power,n):
    t=s.symbols('t')
    tot=0
    for a in f:
        w=a.subs(E,0)
        tot+=s.diff((q+2*t*w+t*t*sum(s.diff(w,i)**2 for i in (x,y,z)))**s.Rational(power,2),t,n).subs(t,0)
    return tot
assert s.simplify(K+R**5*(derivative(-1,4)/72-derivative(1,6)/180))==0
K=s.factor(K)
for i,j in [(x,y),(y,z)]:assert s.simplify(K-K.subs({i:j,j:i},simultaneous=True))==0
print('K4',K)
pair=u*(16*(1-5*u+5*u**2)-1)
opt=(4-s.sqrt(7))/12
assert s.simplify(s.diff(pair,u).subs(u,opt))==0
print('maximum',s.simplify(pair.subs(u,opt)))
w=(4-A(7).sqrt())/12
share=(1-(1-4*w).sqrt())/2
m=A('.000511'); L=A('1.22e19')
def out(*args):
    print(*(v.str(13) if isinstance(v,A) else v for v in args))
out('u and fraction',w,share)
for j in (1,2,3):
    sub={x:1,y:int(j>=2),z:int(j>=3)}
    h=H.subs(sub)/j**3
    b=h/240
    print('components H B A delay K4',j,h,b,16*b,5*b/2,s.simplify(K.subs(sub)))
    if j>1:
        beta=A(int(b.p))/int(b.q)
        threshold=(m**2*L**4/(beta*w*(16*(1-5*w+5*w*w)-1)))**(A(1)/6)
        out('conversion proxy GeV',threshold,'aP',threshold/L)
# Check that the massless charged pole is on the physical radical sheet.
# X=cosh(E/sqrt(2)), spatial q=cos(k1/sqrt(2)) etc in rotated identity.
def vals(p,j):
    t=p/(2*j)**A('.5')
    k=t.cos()
    l=(t*int(j>=2)).cos(); h=(t*int(j>=3)).cos()
    def d(e):
        X=(e/A(2).sqrt()).cosh()
        a=[X,k,l,h]
        P=X*k*l*h
        W=(8-sum(y*y for y in a)-4*P)/3
        return sum((1-y*y)*(y+2*P/y)**2 for y in a)*2/9,W
    lo=p/2;hi=p*2
    for _ in range(100):
        mid=(lo+hi)/2
        v=d(mid)[0]
        if v>0:lo=mid
        else:
            assert v<0
            hi=mid
    E=lo.union(hi)
    assert d(E)[1]*2<A('.1')
    out('massless d² sign bracket, j P E (P²−E²)/P^6 W',j,p,E,(p*p-E*E)/p**6,d(E)[1])
for j in (1,2,3):
    for p in [A('.1'),A('.02')]:vals(p,j)
