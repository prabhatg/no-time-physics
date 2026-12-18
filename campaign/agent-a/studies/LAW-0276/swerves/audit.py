import sympy as S
from flint import arb as A,ctx
from z3 import Reals,Solver,unsat,sat
ctx.prec=184
m,k,d,x,n=S.symbols('m k d x n',positive=True)
p=S.Matrix(S.symbols('p1:4',real=True))
E=S.sqrt(m*m+p.dot(p))
g=S.eye(3)+p*p.T/m**2
def delta(f):
    grad=S.Matrix([f.diff(q) for q in p])
    F=g*grad/E
    return S.factor(E*sum(F[i].diff(p[i]) for i in range(3)))
for a in [*p,E]:
    assert S.simplify(delta(a)-3*a/m**2)==0
assert S.simplify((m/E)*(delta(E**2)-2*E*delta(E))-2*(E**2-m**2)/(m*E))==0
f=x*x*S.exp(-n*x)
shape=S.expand((-(k+d)*f.diff(x)+k*x*f.diff(x,2))*S.exp(n*x))
assert S.expand(shape-k*n*n*x**3-n*(d-3*k)*x*x+2*d*x)==0
r=S.symbols('r')
assert S.limit((S.sinh(2*r)-2*r)/r**3,r,0)==S.Rational(4,3)
print('shell and energy moments exact; Wien polynomial',shape)
def check(tag,*constraints,expected=unsat):
    s=Solver();s.add(*constraints);state=s.check();print(tag,state);assert state==expected
a,b,i,j,q,t,h,v,w=Reals('a b i j q t h v w')
check('timelike heat current sum',a>=0,b>=0,-a<=i,i<=a,-b<=j,j<=b,(i+j)**2>(a+b)**2)
check('positive vacuum increment',a>=0,b>=0,a+b==-q,q>0)
check('negative vacuum increment',a>=0,b>=0,a+b==-q,q<0,expected=sat)
check('spatial curl',t>0,a==b,a-b==t)
check('photon cooling possible',a>0,3*a+b<0,expected=sat)
check('temperature mu y degeneracy',a>0,a==t,4*a==2*t,b-3*a==-h,-2*b==0,v==0)
check('epoch heating budget',a>=0,b>=0,a>=.6065*q,a<=3*b,b<=.001*.26,q>=.002)
def out(name,*v):print(name,*(x.str(10) for x in v))
red=(-A('.5')).exp()
out('cold pressure floor; max transfer',red*A('.1')/(3*A('.26')),3*A('.26')*A('.001')/red)
assert red>A('.6065')
c=A(299792458);distance=A('3.0856775814913673e25')
D=distance/c
eV=A('1.602176634e-19')
k1=A('3e-44')/eV
out('flight seconds, k1 eV/s',D,k1)
for E in [A('1e12'),A('1e15')]:
    out('photon E, shift eV, relative rms, mean-preserving relative rms',E,3*k1*D,(2*k1*E*D+3*(k1*D)**2).sqrt()/E,(2*k1*D/E).sqrt())
C=A(5)/24*(A(5)/3).gamma()*((A(3)/A.pi()).log()*2/3).exp()
out('Poisson fresh-step coefficient',C)
for L in [A('1e-15'),A('1e-13')]:
    G=C*c/L*((A('1e-33')/L).log()*8/3).exp()
    m=A('.05')
    out('memory m, gamma s^-1, heating eV',L,G,3*m*G*D)
    for E in [A('1e12'),A('1e15')]:
        out('neutrino E, relative rms upper, transverse one-axis rms proxy',E,(2*m*G*D*E+3*(m*G*D)**2).sqrt()/E,(2*G*D*(m/E)**3).sqrt())
