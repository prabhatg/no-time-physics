"""Pointwise principal Hessian at a regular isotropic center. Replace derivatives by commuting real variables."""
import sympy as s
from sympy import Matrix,diag
n,y,m,z,c,X,D=s.symbols('n y m z c X D',positive=True)
g=diag(-1,1,1,1)
t,*q=s.symbols('t x1:4')
k=Matrix([t,*q])
Q=sum(i*i for i in q)
def E(h,p):
    a=g*p
    box=p.dot(a)
    return (p*(h*a).T+(h*a)*p.T-box*h-p*p.T*s.trace(g*h)-g*(a.dot(h*a)-box*s.trace(g*h)))/2
def eq(a,b):
    assert all(s.cancel(e)==0 for e in a-b)
def dot(a,b):
    return s.trace(a*g*b*g)
def B(n,y):
    return diag(y*y-2*n*y,y*y,y*y,y*y)
def source(n,y):
    S=diag(1/n,1/y,1/y,1/y)
    a=S*k
    J=n*y**3*(g*S*k.dot(g*a)-a*a.T)
    eq(J,E(B(n,y),k))
    eq(J*g*k,s.zeros(4,1))
    eq(E(g,a),g*a.dot(g*a)-a*a.T)
    assert s.cancel(n*y**3*dot(g,E(g,a))-3*n*y**3*a.dot(g*a))==0
    return J
J=source(n,y)
source(m,z)
# cross current after local metric shift
assert s.cancel(dot(B(m,z),J)-y*y*z*z*(-3*t*t+(2*n/y+2*m/z-1)*Q))==0
print('16 hub source components, transverse Ward identity, leaf and cross Einstein squares exact')
# curvature symmetries at isotropic center
S=[1/n,1/y,1/y,1/y]
R=lambda a,b: 0 if a==b else (D if min(a,b)==0 else X)/3
H=[sum(g[a,a]*S[a]*R(a,b) for a in range(4)) for b in range(4)]
assert sum(R(0,b) for b in range(4))==D
assert sum(g[a,a]*g[b,b]*R(a,b) for a in range(4) for b in range(4))==2*(X-D)
curv=2*n*y**3*sum(H[i]*S[i]**2*k[i]**2 for i in range(4))
assert s.cancel(curv-2*y*y*D/n*t*t-2*(2*n*X-y*D)*Q/3)==0
wave=-3*n*y**3*(-t*t/n**2+Q/y**2)+curv
K=y**3/n*(3+2*D/y)
G=n*y*(3-(4*X-2*D*y/n)/(3*y))
assert s.cancel(wave-K*t*t+G*Q)==0
print('Jacobi curvature plus leaf square recovers both diagonal entries')
# Compare with independent variation of central matter traces.
r=[n,m]; v=[y,z]; w=[a/b for a,b in zip(r,v)]
xx=c*(y**3+z**3-2)
dd=(xx+6*c-3*c*(n*y*y+m*z*z))/2
T=Matrix([12-3/a-9/b+2*xx/b**2-2*dd/(a*b) for a,b in zip(r,v)])
W=diag(n*y**3,m*z**3)
Kt=W*T.jacobian(r)
Gt=W*T.jacobian(v)/3
for i in range(2):
    for j in range(2):
        a,b=v[i],v[j]
        assert s.cancel(Kt[i,j]-3*c*a*a*b*b-int(i==j)*a*a*(3+2*dd/a)/w[i])==0
        assert s.cancel(Gt[i,j]-c*a*a*b*b*(2*w[i]+2*w[j]-1)-int(i==j)*a*a*w[i]*(3-(4*xx-2*dd/w[i])/(3*a)))==0
print('all eight normalized central trace partials match the action')
# Matter sound. F(X)=b X^l + const with timelike derivative v0. Principal field perturbation only.
b,x,l=s.symbols('b x l',positive=True)
P=b*x**l
px=s.diff(P,x)
assert s.simplify(px/(px+2*x*s.diff(px,x))-1/(2*l-1))==0
# Symbol at equality of both gravity speeds, light and two independently normalized sound speeds.
M=diag(1,1,2,3)
M[:2,:2]=Kt.subs({y:1,z:1,n:1,m:1})
assert s.factor(M.det()-54*(1+2*c))==0
print('coincident luminal principal block control det',s.factor(M.det()))
# At a dense central jet replay pressure example using independent exact arithmetic
cc=s.Rational('0.0086543123993')/(1-2*s.Rational('0.0086543123993'))
for u in [s.Rational(1,10000),s.Rational(1,10**9)]:
    sub={c:cc,y:u,z:s.Rational(4,3),n:1}
    h=s.solve(T[1].subs(sub),m)[0]
    sub[m]=h
    assert h>0 and T[1].subs(sub)==0 and T[0].subs(sub)>15.375
    ka=Kt.subs(sub);ga=Gt.subs(sub)
    print('jet y, trace, Kll Gll detK detG',*[f'{float(a):.9g}' for a in [u,T[0].subs(sub),ka[0,0],ga[0,0],ka.det(),ga.det()]])
    assert ka[0,0]>0 and ga[0,0]<0
