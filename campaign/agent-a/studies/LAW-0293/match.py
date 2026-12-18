"""Two field matching. Exact simplifications and Arb checks."""
import sympy as S
from flint import arb as R,ctx
ctx.prec=150
z,s,e,x,y,k=S.symbols("z s E x y k",positive=True)
b=S.Rational(1,2)
a=S.S(1); d=S.S(4); c=(a+d)/2; h=(d-a)/2
mz=S.diag(a,d)+(1-z*z)*b*b*S.eye(2)
B=S.Matrix([[0,b],[b,0]])
D=mz+(s-e**2)*S.eye(2)+2*z*e*B
r=S.sqrt(h*h+4*b*b*z*z*(s+c+b*b))
f=s+c+b*b*(1+z*z)-r
assert S.simplify(S.expand(D.det()).subs(e**2,f))==0
m=S.sqrt(f.subs(s,0))
alpha=S.diff(f,s).subs(s,0)
quartic=S.diff(f,s,2).subs(s,0)/2
mu=m/(2*alpha)
F=S.Rational(1,2)+S.Rational(10,3)*m*m*quartic/alpha**2
def show(tag,u):
    v=S.simplify(u.subs(z,1))
    print(tag,v,'approx',v.evalf(12))
for tag,v in [('m',m),('slope',alpha),('quartic_squared',quartic),('kinetic',2*mu),
              ('free_R',1-m.diff(z)/m),('acceleration',alpha*(1-m.diff(z)/m)),
              ('internal_R',1-mu.diff(z)/mu),('S_drift',F),
              ('gap',3*mu/(8*137**2)),('radius',137/mu)]:
    show(tag,v)
assert S.simplify((3*mu/(8*137**2))*(137/mu))==S.Rational(3,8*137)
assert S.simplify(S.diff(S.sqrt(f),z).subs({s:4,z:1}))==-S.Rational(7,16)
print('adiabatic K shift times capacity',6*S.Rational(7,8)**2/2)
# Projector contraction and collinear threshold.
def P(q,E):
    return (S.eye(2)+S.Matrix([[h,-q*E],[-q*E,-h]])/S.sqrt(h*h+E*E))/2
assert S.simplify(S.trace(P(1,x)*P(-1,y))-(1+(h*h-x*y)/S.sqrt((h*h+x*x)*(h*h+y*y)))/2)==0
u=S.Matrix([2,-1]); v=S.Matrix([2,1])
assert D.subs({s:4,z:1,e:2})*u==S.zeros(2,1)
assert D.subs({s:4,z:1,e:-2})*v==S.zeros(2,1)
L=[(w.T*(S.diag(a,d)+B*B)*w)[0]/5 for w in (u,v)]
bv=[(w.T*B*w)[0]/5 for w in (u,v)]
mt=[S.sqrt((w.T*S.diag(a,d)*w)[0]/5+t*t) for w,t in zip((u,v),bv)]
gap=bv[1]-bv[0]
print('trial b, mass, cut',bv,mt,S.simplify((sum(mt)**2-gap**2)/(2*gap)))
assert sum(mt)**2-gap**2==8*gap
print('spectator bound Kmax',S.sqrt((1+b*b)*(4+b*b))/b)
p=S.symbols('p',positive=True)
energy=S.sqrt(f.subs({z:1,s:p*p}))
l=energy.diff(p,2).subs(p,2)
t=energy.diff(p).subs(p,2)/2
assert l==S.Rational(23,216) and t==S.Rational(5,12)
print('curvatures',l,t)
res=(2*(2-(u.T*B*u)[0]/5))**-1
width=S.simplify(4*(u.dot(v)/5)**2*res**2/(8*(2*S.pi)**2)*(2*S.pi/3)*S.Rational(1,6)**S.Rational(3,2)/(t*t*S.sqrt(l)))
assert S.simplify(width-3/(400*S.pi*S.sqrt(23)))==0
print('threshold law',width)
# Three spatial Pauli shifts T_i=σ_i/2. Photon K=3.
pauli=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-S.I],[S.I,0]]),S.diag(1,-1)]
P0=(1+S.sqrt(6))/2
rho=S.sqrt(P0**2-S.Rational(9,4))
assert S.simplify(1+P0**2-P0-S.Rational(9,4))==0
def pol(q):
    return (S.eye(2)-(rho*pauli[0]+q*S.Rational(3,2)*pauli[2])/P0)/2
amp=S.simplify(S.trace(pol(1)*pauli[1]*pol(-1)*pauli[1]))
assert S.simplify(amp-(3/(2*P0))**2)==0
print('Pauli transverse vertex squared / e²',amp)
# Commuting shifts, off-diagonal mass. Ward contraction from difference of pencils.
k0=S.symbols('k0')
assert S.expand((x*x-y*y)-(x-y)*(x+y))==0
# Isotropic satellite g=2d, optimal collinear Rayleigh trial at component ratio 1/M.
j=S.symbols("j",positive=True)
M=1+2*j
av=2/(1+M**-2)
tv=(2*j/M)/(1+M**-2)
assert S.simplify(av/tv-(2+1/j))==0
print('isotropic K at d=1/4',(av/tv).subs(j,S.Rational(1,4)))
# Arbitrary-precision independent values for static clock and fall.
r=R(5).sqrt()
m2=3-r
alpha=1-1/(2*r)
mz=(R(1)/2-R(11)/(4*r))/(2*m2)
az=(-1/r+R(11)/(8*r**3))/alpha
print('Arb free_R, internal_R, fall',*(u.str(13) for u in (1-mz,1-mz+az,alpha*(1-mz))))
