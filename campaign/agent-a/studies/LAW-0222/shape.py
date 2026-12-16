from flint import arb_poly as P
from finite import A,show,ctx
import sympy as s
from z3 import Real, RealVal, Reals, SolverFor, sat, unsat, Not, And
ctx.prec=280
def check(label,formula,target=unsat):
    u=SolverFor('QF_NRA')
    u.add(formula)
    res=u.check()
    assert res==target
    print(label,res)
Y,U,B,R,F,K,L,Q,Z=Reals("Y U B R F K L Q Z")
# derivative of radial primitive and mixture law, 0<B<R
check('mixture derivative',And(R>B,B>0,Y*(1+R)==R,U*(1+B)==B,
      (Y-U)**2*(1+R)**2*R**2!=(R-B)**2*Y**2*(1-U)**2*(1+R)**2))
check('curvature contrast',And(K>0,K**2*(2*L**2-K*Q)==0,2*L**2!=K*Q))
check('same count units',And(K>0,L>0,K!=1,Q>0,R>0,L**4==Q*R,
    (K*L)**4!=Q*(K**4*R)))
check('different absolute intensity',And(K>0,L>0,K!=1,Q>0,R>0,L**4==Q*R,
    (K*L)**4==Q*(K**4*R)),sat)
check('inverse of mean fails under random calibration',And(L>0,Q>0,L!=Q,
      (L+Q)**2<=4*L*Q))
check('shift, magnetic and opposite charge',And(Y>0,U>0,
   (Y*U*(Q+(F-RealVal(1)/6)*R)+B**2*Z/12)*12 !=
    Y*U*(12*Q+(12*F-2)*R)+(-B)**2*Z))
# Use only exact rationals for z3 divisions, including xi=1/6
x,t,d,a,b,u,v=s.symbols('x t d a b u v', real=True)
def avg(h):return s.integrate(6*t*(1-t)*h,(t,0,1))
h=lambda y:1+4*a*y*d+(6*a*a+2*b)*y*y*d**2
W=lambda x:avg(h(t*x))
F=s.integrate(2*h(x)*x**3*(1-x)*W(x),(x,0,1))
for name,ratio,k in [('link',(1+a*d+b*d*d/2)/s.sqrt(W(1)),s.Rational(1,5)),
                     ('fraction',F/W(1)**2,s.Rational(2,525))]:
    p=s.series(ratio,d,0,3).removeO().expand()
    assert p.coeff(d,1)==0 and s.simplify(p.coeff(d,2)-k*(b-2*a*a))==0
    print(name,p)
# Thin diamond on transverse slices. Integrate the radial square R over both branches.
assert s.simplify(s.integrate(t*x,(x,0,1-t))+s.integrate((1-t)*(1-x),(x,1-t,1))-t*(1-t)/2)==0
assert s.integrate(2*x*x*(1-x),(x,0,1))==s.Rational(1,6)
# Local Mellin polynomial and log moments
p=1-9*u+8*u*(u+1)-4*u*(u+1)*(u+2)/3
assert s.factor(p+(u-1)*(2*u-3)*(2*u-1)/3)==0
assert s.diff(p,u).subs(u,1)==s.Rational(1,3)
assert s.diff(p,u).subs(u,s.Rational(3,2))==-s.Rational(2,3)
z=x+x*x/6
assert s.series(32*(s.log(1+z/4)-z/(4+z)),x,0,4).removeO().expand()==x*x
assert s.expand((z/2+z*z/8)*s.diff(z,x)).coeff(x,2)==s.Rational(3,8)
# Independently differentiate the past and lower tip primitives.
r=s.symbols('r',positive=True)
V=s.integrate(x**3/(1+x)**4,(x,0,r/2))+s.integrate((r-x)**3/(1+x)**4,(x,r/2,r))
q=r*r/(4*(1+r))
assert s.simplify(s.expand_log(V-s.log(1+q)+q/(1+q),force=True).diff(r))==0 and s.simplify(V.subs(r,0))==0
print('local polynomial',s.factor(p),'volume and angular checks passed')
X=P([0,1])
def I(p):return p.integral()(A(1))
for name in ['flat','deSitter','linear','perturbed']:
  for j in [1,2,3]:
    D=A(j)/4
    num={'linear':1+D*X,'perturbed':1+(D*X)**2*A("0.5")}.get(name,P([1]))
    H=num**4
    err=A(0)
    den=A(1)
    if name in ['deSitter','perturbed']:
        den+=D
        w=(1-X)*(D/den)
        # positive binomial series, ratio bounded at first omitted term
        S=P([1])
        c=A(1)
        for k in range(1,81):
            c=c*(k+3)/k
            S+=c*w**k
        H=H*S*(1/den**4)
        err=4*c*(D/den)**80/(1-A(45)/100)
        assert err<1e-21 and D/den*A(84)/81<A(45)/100
    def pair(h):
        # primitive ∫₀ˣ t(x−t)h(t)dt
        g=X*(X*h).integral()-(X*X*h).integral()
        return I(12*(1-X)*h*g)
    W=I(6*X*(1-X)*H)+A(0,err.upper())
    c=(pair(H)+A(0,(err*10).upper()))/W**2
    ratio=num(A(1))/den/W.sqrt()
    fix=ratio*(1-A(105)/2*(c-A(1)/10))
    assert c.rad()<1e-14 and fix.rad()<1e-14
    show(name,D,'W link comparable corrected passes',W,ratio,c,fix,abs(ratio-1)<.01,abs(fix-1)<.01)
