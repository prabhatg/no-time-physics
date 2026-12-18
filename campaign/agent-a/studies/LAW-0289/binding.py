"""Two disjoint unit balls. Exact radial constraint and integrals, then Arb."""
import sympy as s
from flint import ctx,arb
ctx.prec=160
r,u=s.symbols('r u',positive=True)
e=(1-r**2)**4
M=s.simplify(s.integrate(4*s.pi*r**2*e,(r,0,1)))
# Convolution of e with 1/r, before multiplying by G/2
phi=s.factor(4*s.pi*(s.integrate(u*u*e.subs(r,u),(u,0,r))/r+s.integrate(u*e.subs(r,u),(u,r,1))))
assert s.simplify(phi.subs(r,1)-M)==0
assert s.simplify(phi.diff(r).subs(r,1)+M)==0
assert s.simplify(phi.diff(r,2)+2*phi.diff(r)/r+4*s.pi*e)==0
selfterm=s.simplify(s.integrate(4*s.pi*r*r*e*phi,(r,0,1)))
print('M',M,'potential',phi,'self integral',selfterm)
def val(expr):
    p,q=(expr/s.pi**expr.as_powers_dict().get(s.pi,0)).as_numer_denom()
    return arb(int(p))/int(q)*arb.pi()**int(expr.as_powers_dict().get(s.pi,0))
mass=val(M)
G=arb(1)/100
p0=val(s.simplify(phi.subs(r,0)))
ceiling=1+G*p0
assert ceiling<arb(1013)/1000
# X^I=0.1 x^I e. tangential derivative e and radial e+r e'
assert s.expand(e+r*e.diff(r)-(1-r**2)**3*(1-9*r**2))==0
assert 66*ceiling**3/200<arb(35)/100
print('psi upper',ceiling.str(12),'fraction upper',(66*ceiling**3/200).str(12))
for D in [3,4,8]:
    mutual=-G*mass**2/D
    ADM=2*mass
    proper=ADM+G*val(selfterm)-mutual
    assert proper>ADM and mutual<0
    print(D,'ADM proper mutual',*[x.str(13) for x in [ADM,proper,mutual]])
