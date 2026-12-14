"""Local source matching and null-pump countertests. No bulk zero-mode fit."""
import sympy as S
from sympy import Rational as Q
def test(label,expr):
    assert S.simplify(expr)==0,(label,expr)
    print(label,'OK')
f,w,M,L,I,d,N,z,T,r,alpha,gs,M5=S.symbols('f omega M L I d N z T r alpha gs M5',positive=True)
A,B,H,c,h,j,k,b,x,y,m,l=S.symbols('A B H c etaD etaR k b x y m lam')
test('Liouville phase',(4*w*M**2/L)*(A-2*B)*L*I/(2*M**2)-2*w*(A-2*B)*I)
def shift(u,v):return u+k+(c+v)/M**2+2*b/M**4
test('old reduced',A+2*k+4*c/M**2+4*b/M**4-2*shift(B,h)-(A-2*B)-2*(c-h)/M**2)
test('new reduced',shift(B,h)-shift(H,j)-(B-H)-(h-j)/M**2)
# Quadratic counterwave, v Fourier convention exp(-i omega v)
u,v=S.symbols('u v')
pump=S.Function('pump')(u)
J=S.Function('J')(u)
phi=S.Function('phi')(u,v)
du,dv=S.symbols('du dv')
density=J**2*(du*dv+2*B*pump**2*dv**2)
el=sum(S.diff(S.diff(density,a).subs({du:phi.diff(u),dv:phi.diff(v)}),coord)
       for a,coord in [(du,u),(dv,v)])
phase=S.exp(S.I*w*(2*B*S.Integral(pump**2,u)-v))
test('countermode',el.subs(phi,phase/J).doit())
# Scalar and modulus variations on F_ux. Include photon a_v.
q,chi,av,p,g1,g2,b1,b2=S.symbols('q chi av p g1 g2 b1 b2')
ell=(1+g1*q+g2*chi+b1*q*chi)*2*p*av
test('null mixed mass',ell.diff(q,chi).subs(av,0))
test('indirect photon mixing',ell.diff(q,av).subs(chi,0)-2*p*g1)
test('allowed mixed stress', (2*p**2*(B*x*x+2*b2*x*y+H*y*y)).diff(x,y)-4*p**2*b2)
# Explicit DBI determinants with pump E=B=p, transverse countergradient (x,x).
metric=S.diag(-1,1,1,1)
F=S.Matrix([[0,0,p,0],[0,0,-p,0],[-p,p,0,0],[0,0,0,0]])
counter=S.Matrix([x,x,0,0])
test('null DBI',-(metric+F+counter*counter.T).det()-(1-4*p*p*x*x))
S0,P0,t=S.symbols('S P t')
test('DBI fourth',((1-S.sqrt(1-2*t*S0-t**2*P0**2))/t).series(t,0,2).removeO()-S0-t*(S0**2+P0**2)/2)
tension=1/((2*S.pi)**3*gs*alpha**2)
radius4=4*S.pi*gs*d*N*alpha**2
f2=tension*r**2
test('DBI units',16*S.pi**2*f2**2*radius4/(2*r**4*tension)-4*d*N)
test('FG units',32*S.pi**2*f2*(-radius4/(4*r**2))+4*d*N)
test('bulk lambda',M5**Q(3,2)*S.exp(S.sqrt(2)*chi/M5**Q(3,2)).diff(chi).subs(chi,0)/S.sqrt(2)-1)
norm=S.integrate(z**-3,(z,l,S.oo))
test('UV norm',norm-1/(2*l**2))
assert S.limit(norm,l,0,dir='+')==S.oo
# Plane-wave extraction of forward x^2 y^2 vertex. Formal momenta +p,-p,+k,-k,
# null p,k and p.k=1. Derivative i stripped in four-derivative products.
a1,a2,a3,a4=S.symbols('a1:5')
X=a1+a2; Y=a3+a4
X1=a1-a2; Y1=a3-a4
# Ric_hat pieces with two probe derivatives, projected on k,k
Ric=-2*X/(1+X)+4*X1**2/(1+X)**2
for name in ['photon','hyper']:
    # d(q/Phi) terms parallel to p drop upon Ric_hat:pp or Ric_hat:pk contraction
    # since p^2=0. Scalar curvature and trace terms vanish.
    vertex=(Ric*Y1**2/(1+X)**2).series(a1,0,2).removeO().series(a2,0,2).removeO()
    extract=lambda e:e.expand().coeff(a1).coeff(a2).coeff(a3).coeff(a4)
    test('forward Weyl '+name,extract(vertex)/extract(X1**2*Y1**2)+2)
# Independent gravitational photon cross-check, 1203.1689 (3.1)-(3.3)
def DH(ric,riem,grad,box):
    return S.Matrix([ric-2*(grad-box),riem+grad-box])
spin=DH(-4,-9,-7,-18)
assert spin==S.Matrix([-26,2])
hyper=spin+DH(4,-6,-8,-12)
assert hyper==S.Matrix([-30,0])
test('hyper c in 32 pi^2 f^2',Q(2,180)*hyper[0]+Q(1,3))
# Euclidean background-gauge trace check with explicit SO(10) Clifford realization.
from sympy.physics.matrices import msigma
one=S.eye(2); sx,sy,sz=map(msigma,[1,2,3])
gammas=[S.kronecker_product(*([sz]*i+[a]+[one]*(4-i))) for i in range(5) for a in (sx,sy)]
P=(S.eye(32)+S.kronecker_product(*([sz]*5)))/2
def gen(i,j):
    V=S.zeros(10);V[i,j]=1;V[j,i]=-1
    return V,gammas[i]*gammas[j]/2
for idx in [(0,1),(0,4)]:
    V,D=gen(*idx)
    for ij in [(0,1),(0,4),(1,2),(4,8)]:
        W,E=gen(*ij)
        test('spin trace '+str((idx,ij)),S.trace(V*W)-S.trace(P*D*E)/2)
    Ric00=S.diag(1,*([0]*9))
    test('vector curvature insertion '+str(idx),S.trace(Ric00*(-2*S.I*V)**2)-4)
test('supertrace identity',10-Q(16,2)-2)
a=S.symbols('a',positive=True)
test('triangle radial integral',S.integrate(t/(t+a)**3,(t,0,S.oo))-1/(2*a))
test('bubble moment',S.integrate(t*(1-t),(t,0,1))-Q(1,6))
# Units of 32 pi^2 f^2, Lorentzian
hyp=-Q(2,6)
pair=-4
W=pair-2*hyp
radial=S.expand(8*hyp+W+2*N*pair)
relative=S.expand(2*N*pair*(N+1)/N)
test('radial WZ',radial+8*N+6)
test('relative curvature',relative+8*(N+1))
test('eta difference',radial-relative-2)
print('source units c=etaD',radial,'etaR',relative,'difference',radial-relative)
# Exploratory radial profiles. k denotes positive Euclidean momentum magnitude.
k=S.symbols('k',positive=True)
K=(k*z)**2*S.besselk(2,k*z)/2
test('Dirichlet profile',S.expand_func(K.diff(z,2)-3*K.diff(z)/z-k*k*K))
test('small k FG',K.series(z,0,4).removeO()-1+(k*z)**2/4)
G=z*z*S.besselj(2,k*z)
test('timelike regular branch',S.expand_func(G.diff(z,2)-3*G.diff(z)/z+k*k*G))
test('Jordan improvement',3*(-f/3)**2/(2*M**2)-f*f/(6*M**2))
