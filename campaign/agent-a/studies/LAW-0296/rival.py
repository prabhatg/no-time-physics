"""Single spinor. Exact Taylor coefficients, zero counts and free pole tests."""
import sympy as s
from itertools import product
from collections import Counter

counts=Counter()
for c in product(map(s.Rational,(-1,'-1/2',0,'1/2',1)),repeat=4):
    k=sum(abs(v)!=1 for v in c)
    if any(abs(v)!=1 and v!=sum(c) for v in c):continue
    S=sum(c)
    W=2-(S**2-sum(v*v for v in c))/6
    # All sines chosen positive. Other signs conjugate the Jacobian.
    sine=[s.sqrt(1-v*v) for v in c]
    J=s.Matrix(4,4,lambda i,j:c[i]*(S-c[i])/3 if i==j else -sine[i]*sine[j]/3)
    orientation=s.sign(J.det())
    assert orientation in (-1,1)
    counts[k,W,orientation]+=2**k
# Global shift by pi in all four components is a free involution.
assert all(v%2==0 for v in counts.values())
assert [sum(v//2 for (k,w,o),v in counts.items() if o==q) for q in (-1,1)]==[36,36]
print('free zeros: k W orientation count')
for key,v in sorted(counts.items()):
    print(*key,v//2)

p=s.symbols('p0:4')
q=sum(x*x for x in p)
f=sum(x**4 for x in p)
h=sum(x**6 for x in p)
# d_i=sin p_i times the average cosine of the other three
d3=[-x**3/6-x*(q-x*x)/6 for x in p]
d5=[x**5/120+x**3*(q-x*x)/36+x*(f-x**4)/72 for x in p]
d2=q+sum(2*x*y+y*y+2*x*z for x,y,z in zip(p,d3,d5))
assert s.expand(d2-q+q**2/3-q**3/36-(60*q*f-48*h)/720)==0
print('massless d^2 through degree six: q - q^2/3 + q^3/36 + q*f/12 - h/15')
r3=[y/2-x**3/3 for x,y in zip(p,d3)]
r4=sum(2*x*y for x,y in zip(p,r3))+(3*q/4)**2
assert s.expand(r4-(s.Rational(9,16)-s.Rational(1,6))*q**2+2*f/3)==0
print('repair quartic: 19*q^2/48 - 2*f/3')

t=p[0]
axis=((s.sin(t)*(2+s.cosh(t)))**2-(s.sinh(t)*(2+s.cos(t)))**2)/9
axisW=2-(s.cosh(t)*s.cos(t)+2*s.cosh(t)+2*s.cos(t)+1)/3
assert s.series(axis,t,0,10).removeO()==-t**8/378
assert s.series(axisW,t,0,10).removeO()==-t**8/6048
print('axis Euclidean inverse at p0=i*p: order-eight coefficient -1/378')
Y=s.symbols('y1:4')
X,m=s.symbols('X m')
A=sum(Y)
B=(A**2-sum(y*y for y in Y))/2
V=sum(1-y*y for y in Y)
W=2-(B+A*X)/3
nearest=W**2+(1-X**2)*(A/3)**2+sum((1-y*y)*((X+A-y)/3)**2 for y in Y)
witness=s.expand(9*nearest.subs(dict(zip(Y,[0,1,1]))))
assert s.expand(witness-(X-8)**2+31)==0
print('nearest witness 9T:',witness)
R=m+W/2+(1-X**2+V)/2
N=A/6+X/2
T=R**2+(1-X**2)*N**2+sum((1-y*y)*((X+A-y)/6+y/2)**2 for y in Y)
T=s.Poly(T,X)
assert T.degree()==2 and s.expand(T.nth(2)+m+17*V/36+s.Rational(5,4)-B/6)==0
print('repair: degree 2, X^2 coefficient -m-17V/36-5/4+B/6')
t=s.symbols('t',positive=True)
u=1-t
R=m+u*W+t*(1-X**2+V)
N=u*A/3+t*X
T=s.Poly(R**2+(1-X**2)*N**2+sum((1-y*y)*(u*(X+A-y)/3+t*y)**2 for y in Y),X)
C=(u**2/9-2*t**2)*V-t**2-4*u*t+2*u*t*B/3-2*t*m
assert T.degree()==2 and s.expand(T.nth(2)-C)==0
endpoints=[s.factor(C.subs({**dict.fromkeys(Y,j),m:0})) for j in (0,1)]
tc=1/(7+s.sqrt(57))
assert s.simplify(endpoints[0].subs(t,tc))==0
assert s.expand(endpoints[1]+t**2+2*u*t)==0
print('C2 endpoints at m=0',endpoints,'boundary',tc.evalf(12))
r3=[u*y-2*t*x**3/3 for x,y in zip(p,d3)]
r4=sum(2*x*y for x,y in zip(p,r3))+((u/2+t)*q)**2
assert s.expand(r4-((u/2+t)**2-u/3)*q**2+4*t*f/3)==0
assert s.expand(T.as_expr().subs(dict.fromkeys(Y,0))-(m+2*u+4*t)**2-C.subs(dict.fromkeys(Y,0))*X**2)==0
print('normalized derivative',s.expand(u+t),'axial quartic magnitude at boundary',(8*tc/3).evalf(12))
