"""L=1 in dimensionless quadrature formulas."""
from flint import arb as R, ctx
import sympy as s
from z3 import Solver, Reals, sat, unsat
ctx.prec=180
r,t,d,a=s.symbols('r t d a',positive=True)
P=(t**2-(r-d)**2)/(4*r*d)
B=s.diff(r*P,r).subs(r,t)
assert s.simplify(B-(1-t/d)/2)==0
W=s.integrate(B,(t,d/2,1))
assert s.simplify(W-(s.Rational(1,2)-1/(4*d)-3*d/16))==0
U=4*s.pi*a**3/3
W2=s.integrate(4*s.pi*(d*W)**2,(d,0,a))
top=s.integrate(4*s.pi*d**2*W,(d,0,a))/U
assert s.simplify(W2-s.pi/4*(a-2*a**2+11*a**3/6-3*a**4/4+9*a**5/80))==0
assert s.simplify(top-(s.Rational(1,2)-3/(8*a)-9*a/64))==0
print('Tangent shell derivative, L2 norm and top-hat integral passed')
def check(label,*cs,expected=unsat):
    sol=Solver()
    sol.add(*cs)
    res=sol.check()
    assert res==expected
    print(label,res)
e,q,b,g,m,c=Reals('e q b g m c')
check('energy reallocation',e>=0,q>=0,e+q<=b,4*e*q>b*b)
check('canonical gain',q>=0,m>0,c*c>m*m*q,2*c*c<=m*m*2*q)
check('passive readout rescaling',g>0,g<1,c*g==1,c>1000,expected=sat)
check('unfunded kick at rest',e>0,q==0,b==0,e+q<=b)
pi=R.pi()
print('HL mL a/L beta_full_max abs_beta_witness beta_difference_piece_max beta_full_potential_max')
for h in [R('.01'),R(1)]:
    for mu in [R('.3'),R(1)]:
        for ep in [R('.1'),R('.01'),R('.0001'),R('.000001')]:
            A=(4*pi*ep**3/3).sqrt()
            D=(pi/4*(ep-2*ep**2+11*ep**3/6-3*ep**4/4+9*ep**5/80)).sqrt()
            F=D+A*(mu**2/6+mu**4/120)
            G=A*mu*(R(1)/2+mu**2/24)
            pref=3*h**2/R(2).sqrt()
            full=pref*(D**2+F**2+G**2).sqrt()
            pot=pref*A*mu**3/48
            witness=pref*A*abs(R(1)/2-3/(8*ep)-9*ep/64)
            assert 0<pot<witness<full
            if ep<R('2e-6'):assert full<R('.01')
            print(*(v.str(9) for v in [h,mu,ep,full,witness,pot,pref*G]))
