"""Exact O(4) angular integrations and heat-kernel coefficients, one Dirac species."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=144
u=S.symbols('u',positive=True)
def avg(f):
    return S.factor(sum(t*S.rf(S.Rational(3,2),i)/S.rf(2,i)
       for i,t in enumerate(S.Poly(S.expand(f),u).all_coeffs()[::-1])))
def der(t,s):
    return (t-2*u*(1-u)*t.diff(u),s+2*u*(1-u)*s.diff(u)/3)
# Sign convention for result rows: multiply by e² c J, c=-1/(2 Lambda²).
# Fermion denominator expansion and vertex derivative in Feynman gauge
F=[der(-4*u*u,2*u-4*u*u),der(6*u,2*u),( -4*u*u*(2*u-1),4*u*u*(2*u-1)/3),(0,5)]
F[1]=(F[1][0],F[1][1]-6*u)
C=[(-2*u*(2*u-1)*(4*u-3),(16*u**3-16*u**2-10*u+5)/3),
   (4*u*(2*u-1),-8*u*u/3),F[2],(0,S.Rational(10,3))]
for label,rows in [('Feynman',F),('Coulomb',C)]:
    table=S.Matrix([[avg(v) for v in row] for row in rows])
    dif=sum(table[:,1])-sum(table[:,0])
    print(label,table,'space-time',dif)
    assert dif==S.Rational(5,3)
# Explicit free index trace using Weyl matrices for one chirality, k=(t,0,0,r).
t,r=S.symbols('t r',real=True)
I=S.I
P=[I*S.eye(2),S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.diag(1,-1)]
d=r*P[3]; G=d-I*t*S.eye(2) # k²=1
def ang(z):
    z=S.Poly(S.expand(z),t,r)
    return sum(c*S.rf(S.Rational(1,2),a//2)*S.rf(S.Rational(3,2),b//2)/S.rf(2,(a+b)//2)
               for (a,b),c in z.terms() if not (a%2 or b%2))
def direct(j):
    H=P[j]; D=H if j else S.zeros(2)
    ds=2*r if j==3 else 0
    Gj=-G*H*G
    ins=-Gj*d*r*r*G-G*(D*r*r+d*ds)*G-G*d*r*r*Gj
    R=[S.zeros(2) for _ in range(4)]
    for i,V in enumerate(P):
        R[0]-=V*ins*V
        if i:
            R[1]-=2*r*r*V*Gj*V+(ds*V+D*V*d)*G*V+V*G*(ds*V+d*V*D)
            if i!=3:R[2]+=2*r**4*V*Gj*V
            R[3]+=D*V*V+V*D*V+V*V*D
    return S.Matrix([[ang(S.trace(H.conjugate().T*q)/2) for q in R]])
W=S.Matrix.vstack(*(direct(j) for j in range(4)))
print('independent Pauli trace, time x y z',W)
assert S.Matrix.hstack(W[0,:].T,(W[1,:]+W[2,:]+W[3,:]).T/3)==S.Matrix([[avg(v) for v in row] for row in F])
# Dirac determinant in a constant field, x=proper time * charge * field.
x,s=S.symbols('x s',positive=True)
v=1/(2*s)
vz=v*x/S.tanh(x)
H=S.series((x/S.sinh(x))*(2*S.cosh(x)*(8*v*v+4*v*vz+3*vz**2)
              -(x/s)*S.sinh(x)*(2*v+3*vz))/v**2,x,0,3).removeO().expand()
assert H==30+S.Rational(20,3)*x*x
electric=S.simplify(-s*v**2*H.coeff(x,2)*3*s)
magnetic=S.simplify(-2*s*S.diff(S.sqrt(s),s,2)/S.sqrt(s)*s)
photon=(magnetic-electric)*S.Rational(2,3)
print('heat insertion',H,'E B speed',electric,magnetic,photon)
assert S.simplify((dif-photon)*(-S.Rational(1,2)))==1
print('split / (e²J/Lambda²)',(photon-dif)/2)
print('zero if determinant squared shell ratio',dif/photon)
def out(*xs):print(*(x.str(11) if isinstance(x,A) else x for x in xs))
coef=1/(4*137*A.pi())
out('e²/(16pi²)',coef,'shell .01',coef/10000)
for limit in ('1e-15','1e-20'):
    out('tolerance, shell fraction',limit,(A(limit)/coef).sqrt())
m=A('0.000511')
for P0 in ('10e3','2.3e6'):
    p=A(P0)
    out('electron GeV',p,'linear only',m*m/(2*p*p))
    for L in map(A,('1e12','1e15')):
        y=min(A(1),m*L/(A(3).sqrt()*p*p))
        out('Lambda, optimal remaining fraction, critical delta',L,y,m*m/(2*p*p*y)+3*y*p*p/(2*L*L))
out('historical split at 370 km/s',A(80)/2673*(A(370)/A('299792.458'))**2)
