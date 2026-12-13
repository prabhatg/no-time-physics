"""Quartic contacts, pressure and exploratory two-end magnetic biases."""
import sympy as s
x,y,e,u,z,K,t,p,q,m,S,P,A,T,b,X=s.symbols('x y e u z K t p q m S P A T b X', positive=True)
def equal(label,lhs,rhs):
    assert s.factor(lhs-rhs)==0,(label,s.factor(lhs-rhs))
    print(label,s.factor(rhs))

# Canonical normalization and derivative of the relative threshold
equal('F4',s.series((1/(2*T)+t*A)/(1+t*z)**2,t,0,2).removeO().coeff(t), A-z/T)
Z=-q**2*s.log(m+q*p)/(4*s.pi**2)
equal('radial trilinear',Z.diff(p).subs(p,0),-q**3/(4*s.pi**2*m))
equal('radial contact',Z.diff(p,2).subs(p,0)/2,q**4/(8*s.pi**2*m**2))
U=-T+S+(1/(2*T)+A)*S**2
pressure=U-2*S*U.diff(S)
equal('stress residual',s.expand(-U*pressure+T*T).coeff(S,2),-2*T*A)
equal('normal leading',s.series((-pressure/(-U)).subs(S,-X/2),X,0,2).removeO(),1-X/T)
# Check the light hyper threshold without theta identities.
f=s.series((x/s.tanh(x))*(1),x,0,6).removeO()
g=s.series(x/s.sinh(x),x,0,6).removeO()
comb=s.expand(g*g.subs(x,y)-f*f.subs(x,y))
equal('hyper heat kernel order four',s.expand(comb.subs({x:x*t,y:y*t})).coeff(t,4),
      (x*x-y*y)**2/24)

# Euclidean tangent two-form components (01,02,03,23,31,12).
def norm(f):return sum(i*i for i in f)
def pf(f):return sum(a*c for a,c in zip(f[:3],f[3:]))
def two(f,g):
    X,Y=norm(f),norm(g)
    M=sum(a*c for a,c in zip(f,g))
    d=[a-c for a,c in zip(f,g)]
    L,P,R=norm(d),pf(f),pf(d)
    return L+X*Y-M**2+P**2+R**2-(X+Y)*L/2+(s.Rational(1,2)-K)*(L**2-4*R**2)
G=[0,0,0,0,0,y]
c=(x*x+x*y+y*y)/3
equal('one plane',two([0,0,0,0,0,x],G),(x-y)**2*(1-c)-(K-s.Rational(1,3))*(x-y)**4)
for name,F in [('y',[0,e,0,0,0,x+u]),('z',[0,0,e,0,-u,x])]:
    expr=s.expand(two(F,G))
    raw=expr.coeff(u,2).subs(e,0)-expr.coeff(e,2).subs(u,0)
    equal('photon raw '+name,raw,-x*x+(1-4*K)*(x-y)**2)
    equal('photon normalized minus ND '+name,raw+x*x+(x-y)**2,
          -4*(K-s.Rational(1,2))*(x-y)**2)
# Euclidean time and space slopes of a single ND scalar.
metric=s.eye(4)+s.Matrix([e,u,0,0])*s.Matrix([[e,u,0,0]])
d=s.zeros(4)
d[1,2]=x-y
d[2,1]=-d[1,2]
N=s.sqrt(metric.det())*(1-((metric.inv()*d)**2).trace()*z/4)
zero={e:0,u:0}
equal('ND Hessian spatial minus temporal', (N.diff(u,2)-N.diff(e,2)).subs(zero),-z*(x-y)**2)

# Ward factorization. Spinors are columns, with square spinors spanning the kernel.
lam=s.Matrix([[1,0,x,y],[0,1,u,e]])
tilde=s.Matrix([[-x,-u,1,0],[-y,-e,0,1]])
assert lam*tilde.T==s.zeros(2)
def pair(a,i,j):return a[:,[i-1,j-1]].det()
# Momentum conservation maps the stress contraction [13]<34> to -[12]<24>.
equal('opposite helicity stress',
      (pair(tilde,1,3)*pair(lam,3,4))**2,(pair(tilde,1,2)*pair(lam,2,4))**2)
