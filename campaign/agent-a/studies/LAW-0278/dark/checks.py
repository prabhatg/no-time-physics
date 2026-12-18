import sympy as s
import z3 as z
from flint import arb as A,ctx
ctx.prec=160
x=s.symbols('x',positive=True)
u=(1-x*x)/2
d=4*x*(1-x*x)
def avg(v):return s.integrate(s.cancel(d*v),(x,0,1))
moments=[avg(v) for v in [1,x,u,1-u,u*u,u*u/x]]
assert moments==[1,s.Rational(8,15),s.Rational(1,3),s.Rational(2,3),s.Rational(1,8),s.Rational(16,35)]
print('number, mass, momentum, birth energy, momentum², momentum²/mass',moments)
def out(label,*vals):
    print(label,*[v.str(10) for v in vals])
t0=A(1)/10**5
j=A(10**11)
target=A(27)/5
b=A(1)/10**12
nu=A(7)/8*(A(4)/11)**(A(4)/3)
for r in [0,.5,1,2]:
    t=t0*r
    branch=t**2/(4*A.pi())
    dark=j*branch*8/15
    out('t fraction, width ratio, rest ratio',A(r),branch,dark)
    assert dark<5.3 or dark>5.5
    if r:
        fitted=target*15/(8*branch)
        out('J to fit',fitted)
        assert (fitted*branch*8/15).contains(target)
out('w_rec upper, relative energy excess today upper',A(2)/7*(b*1091)**2,A(3)/7*b*b)
def excess(a):
    return 900*target*a/nu*(A(3)/7)*(b/a)**2
out('kinetic deltaNeff upper early and recombination',excess(A(1)/10**8),excess(A(1)/1091))
assert excess(A(1)/10**8)<A('.1')
out('radiation-like deltaNeff total upper era, latest switch for <.1',900*target/1091/nu,nu/(10*900*target))
p,e,a,t,r,q,Jz=z.Reals('p e a t r q Jz')
def test(tag,want,*conds):
    solver=z.SolverFor('QF_NRA')
    solver.add(*conds)
    result=solver.check()
    print(tag,result)
    assert result==want
test('late-cold',z.unsat,24*p>=1,3*e==2,100*p<=e)
test('early-hot',z.unsat,a>0,100*a<1,105*p<=16*a**2,15*e>=8,100*p>=e)
test('scale-free-rival',z.sat,t>0,Jz>0,q>0,r==2,q!=Jz,q*(r*t)**2==Jz*t*t)
test('fixed-production-rival',z.unsat,t>0,Jz>0,r>1,Jz*(r*t)**2==Jz*t*t)
radiation=(1+A('3.044')*nu)/900
branch=t0*t0/(4*A.pi())
fitted=target*15/(8*branch)
def launch(J):return radiation/(J*(1+branch/3))
out('radiation overspend ratios primary and fitted',b/launch(j),b/launch(fitted))
assert b>launch(j)>launch(fitted)
out('compatible launch primary, fitted, fitted w_rec upper',launch(j),launch(fitted),A(2)/7*(1091*launch(fitted))**2)
out('rest ratio at frozen launch with radiation fixed',radiation/b/(1+branch/3)*branch*8/15)
