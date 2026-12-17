from flint import arb as A,ctx
import sympy as S
from z3 import Reals, Solver, sat, unsat
ctx.prec=180
s,z=S.symbols('s z')
V=lambda x:(1-x**2)**2
assert S.expand(V(s)-V(z)-S.diff(V(z),z)*(s-z) - (s-z)**2*((s+z)**2+2*(z*z-1)))==0
E=V(z)+4*z*z*(z*z-1)
P=4*z*z*(z*z-1)-V(z)
assert S.factor(E-(z*z-1)*(5*z*z-1))==0
assert S.factor(P-(z*z-1)*(3*z*z+1))==0
print('global tangent and stationary stress identities passed')
def line(tag,*v):print(tag,*[A(w).str(11) for w in v])
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
for e in [A('.5'),A(1)]:
    z=((6+(16+20*e).sqrt())/10).sqrt()
    q=(8*z**3*(z*z-1)).sqrt()
    w=(3*z*z+1)/(5*z*z-1)
    line('e z r/f qmax omega/m w',e,z,z.sqrt(),q,q/(32*z*z).sqrt(),w)
    assert w>A('.6') and w<1
q0=A('1.2519215655331959e-9')*f/(A(3).sqrt()*M)
line('qarrival_abs min_energy_upper',q0,q0*q0/2)
T=A('1.5641040270572002')
line('phase offset |mean_direction| in balanced case',A.pi()/2-T,T.cos())
P=A('2.10255241e-9')
sig=A('2.15763715e-6')
for w in [A(1),A('.75'),A('.5'),A('.25'),A(0)]:
    slope=(2*w-1)*A('.002259')
    s=slope*sig
    b=s*s/(s*s+P)
    line('plusWeight slope signed_entropy beta',w,slope,s,b)
def test(name,expected,*conds):
    solver=Solver()
    solver.add(*conds)
    assert solver.check()==expected
    print(name,expected)
x,y,q,w,d,h,t=Reals('x y q w d h t')
test('no_soft_circular_state',unsat,x>1,(5*x*x-1)*w==3*x*x+1,5*w<=3)
test('nonzero_inhomogeneous_stationary',unsat,x>0,y>x,q>=0,x*(x*x-1)>=q,y*(y*y-1)<=q)
test('amplitude_fixed_slope_unseen',sat,d>0,t>0,h==w*t+(1-w)*t,h==t,w*d-(1-w)*d==0,w>=0,w<=1)
test('cannot_reverse_beyond_input',unsat,d>0,w>=0,w<=1,(2*w-1)*d< -d)
