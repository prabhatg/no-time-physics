from flint import arb,ctx
from z3 import Real, Solver, Q, Or, sat, unsat
ctx.prec=160
m=Real('m')
def test(name,*conditions,answer=unsat):
    S=Solver()
    S.add(m>=101,m<=Q(12767,100),*conditions)
    print(name,S.check())
    assert S.check()==answer
for name,hi in [('DY unit charge',574),('direct stau',339)]:
    test('outside '+name,Or(m<100,m>=hi))
test('13 TeV prompt e or mu reach',m>=150)
test('8 TeV mu gap above 114',m>=114,Or(m<114,m>=153))
test('8 TeV e overlap',m>=129)
test('tau overlap',m>=125,m<=150,answer=sat)
test('tau uncovered',m<125,answer=sat)
x=arb(30)
pi=arb.pi()
Y=45*x*x.sqrt()*(-x-arb(1)/2).exp()/(12*pi**4*100)
L=(pi/45).sqrt()*10*arb('1.22e19')*arb('127.67')*arb('1e-4')/x
finish=1/(1/Y+L)
omega=2*101*arb('2.7e8')*finish
water=arb('127.67')*arb('1e-29')/arb('6e-5')
for label,val in [('Y initial floor',Y),('inverse yield exposure cap',L),('Y final floor',finish),('Omega h2 floor',omega),('water ceiling',water),('ratio floor',omega/water)]:
    print(label,val.str(12))
assert water<arb('2.13e-23') and omega>arb('1e-7')
om=Real('omega')
test('water above ceiling',om>Q(213,10**25),6*10**24*om<=m)
test('no primordial production',om==0,6*10**24*om<=m,answer=sat)
