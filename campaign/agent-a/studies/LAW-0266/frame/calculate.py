"""Conditional local counterexamples. No external files or simulations."""
from flint import arb as A, ctx
import sympy as s
import z3 as smt
ctx.prec = 220
def show(name,*values):
    print(name,*[A(v).str(12) for v in values])
def test(name,expected,*eq):
    r=smt.Solver()
    r.add(*eq)
    got=r.check()
    print(name,got)
    assert got==expected
    if got==smt.sat:
        m=r.model()
        print('model',*(f'{j}={m[j]}' for j in sorted(m.decls(),key=str)))
def zero(expr):
    assert s.simplify(expr)==0,expr

z,x,y,l,f=s.symbols('z x y l f',positive=True)
def jet2(expr):
    return s.expand(expr-sum(s.diff(expr,z,i).subs(z,1)*(z-1)**i/s.factorial(i) for i in range(3)))
def I(expr):
    return s.simplify(s.limit(expr,z,0)-expr.subs(z,1)+(s.limit(expr.diff(z),z,0)+expr.diff(z).subs(z,1))/2)
def cart(expr):
    return expr.subs(z,(x*x+y*y)/(f*f))
def derivative(expr,i,j,o):
    return s.simplify(s.diff(expr,x,i,y,j).subs({x:o,y:0}))

swap=(s.exp(l*y)-1)*cart((1-z)**2)
zero(swap.subs(y,0))
for n in range(3):
    for i in range(n+1):
        zero(derivative(swap,i,n-i,f))
for i,j,ref in [(0,1,l),(2,0,0),(0,2,l*l)]:
    zero(derivative(swap,i,j,0)-ref)
zero(derivative(swap,2,1,f)-8*l/f**2)
zero(derivative(swap,3,1,f)-24*l/f**3)
print('q2 origin dY dXX dYY, cold dXXY',*[derivative(swap,i,j,t) for i,j,t in [(0,1,0),(2,0,0),(0,2,0),(2,1,f)]])
a,b,c,d=smt.Reals('a b c d')
# q=a+bz+cz²+dz³. Normalize q(0)=1, keep value and slope at 1.
base=[a==1,a+b+c+d==0,b+2*c+3*d==0]
test('q2_swap',smt.sat,*base,d==0)
test('q2_mixed_known',smt.unsat,*base,d==0,2*c+6*d==0)
test('q3_mixed_known',smt.sat,*base,2*c+6*d==0)
test('quadratic_changes_I',smt.unsat,d==0,2*(a-(a+b+c+d))+b+(b+2*c+3*d)!=0)
# F = -z² log z in units of the common one-loop coefficient C.
R=jet2(-z*z*s.log(z))
T=s.expand(R-(1-z)**4/2)
for i,v in enumerate([s.Rational(1,2),-2]):
    zero(s.limit(R.diff(z,i),z,0)-v)
    zero(s.limit(T.diff(z,i),z,0))
for i in range(4):
    zero((R-T).diff(z,i).subs(z,1))
zero(I(R)+s.Rational(1,2));zero(I(T))
zero(I(z*(1-z)**3)-s.Rational(1,2))
print('R T I(R) I(T)',R,T,I(R),I(T))
print('d3z d4z R at one and T at one',*[s.diff(g,z,i).subs(z,1) for g in (R,T) for i in [3,4]])
zero(derivative(cart(T-R),4,0,f)+192/f**4)
# nonnegative residual on (0,1] via -log z>=1-z+(1-z)^2/2
zero(T-z*z*(-s.log(z)-(1-z)-(1-z)**2/2))
n=smt.Int('n')
test('single_degree',smt.sat,n>=3,2*a==-1,n*a==-2)
test('another_degree',smt.unsat,n>=3,n!=4,2*a==-1,n*a==-2)
u,eps=smt.Reals('u eps')
# u multiplies -z² log² z. After subtraction the extra residual has values u, -2u.
R2=jet2(-z*z*s.log(z)**2)
zero(I(R2))
zero(s.limit(R2,z,0)-1);zero(s.limit(R2.diff(z),z,0)+2)
test('double_log_shift',smt.unsat,u!=0,eps+u==0,-4*eps-2*u==0)
# Explicit change of units or finite compensator. b here models log A.
B,L=s.symbols('B L',real=True)
x0=s.exp(4*B)
for k in (0,1,2):
    P=z**(2*k)
    # m²/m²(f)=z^k. Scale μE=e^B μJ adds -2B, canceled by mass +2B.
    zero(-x0*P*(L+2*B-2*B)+x0*P*L)
    zero(-x0*P*(L+2*B)+x0*P*L+2*B*x0*P)
    print('k I(z^2k) R2proj(z^2k)',k,I(P),jet2(P))

M=A('2.435e18'); F=(M*A('.938272')).sqrt()
G=A('1555848.307');H2=G**4/(3*M**2)
scale=A('.002030978105')
lam=4/(A(6).sqrt()*M); S=3*H2*scale
W=S/lam
B0=16*A.pi()**2
C=(15*A(45000)**4+6*A(300000)**4+2*A(1100)**4)/B0
budget=A('.052662')*H2
cold=8*lam*W/F**2
show('f G H2 slope matterDelta0',F,G,H2,S,W)
show('C C/2G^4 C/2W',C,C/(2*G**4),C/(2*W))
show('q2 unit-force dXXY dYY/H2 allowed_c',cold,lam**2*W/H2,A('.005')*W)
show('q2 force at epsilon=1e-6, 2nd harmonic',S*(2*A('1e-12')+A('5e-25')))
show('q4 relative tolerance tilt curvature',A('.01')*W/C,budget*F**2/(4*C))
show('q4 scale, mixed derivative dXXXX, ratio to 1632 G^4/f^4',(2*F**8/C).root(4),-192*C/F**4,192*C/(1632*G**4))
show('q4 cost at z=1/2 over W',C*(A(2).log()-A('.625'))/4/W)
show('q4 if hard double-log coefficient u, largest abs u from curvature after exact force refit', budget*F**2/(4*C))
# If -u C z² ln² z is added, a higher Wilson coefficient z(1-z)^k can refit the curvature.
for r in [scale,14*scale, A('.45'), F/2]:
    v=(r/F)**2
    U=-v.log()-(1-v)-(1-v)**2/2
    val=C*v*v*U
    slope=C*v*(2*U-(1-v)**2)
    # leading reference hilltop term V_z=-4 G^4 z
    show('r z T/W dT/dz over 4G^4z',r,v,val/W,slope/(4*G**4*v))
    assert U>0
# Selectively replace m² by m² [h+(1-h) z], keeping the cold total mass.
for h in [A('.000001'),A('.01'),A('.1'),A('.5')]:
    # residual from jet subtraction at z=1. C=1.
    R0=-h*h*h.log()-(1-h)+A('1.5')*(1-h)**2
    Rp=-(1-h)*h*(2*h.log()+1)+(1-h)-3*(1-h)**2
    residual=Rp+4*R0
    show('h R0 Rprime0 q4 refit remaining derivative',h,R0,Rp,residual)
    assert residual>0
assert C/(2*W)>A('1e16') and A('.01')*W/C<A('1e-18')
# Strict mismatch if a positive hard contribution changes the shape while retaining the same cold pole.
n=s.symbols('n',integer=True,positive=True)
def coeff(n):return 2/(n*(n-1)*(n-2))
def rest(n):return (2*n-6)/((n-1)*(n-2))
zero((n-4)*coeff(n)-(rest(n)-rest(n+1)))
zero(rest(s.Integer(5))-s.Rational(1,3))
print('tail mass',rest(s.Integer(5)))
