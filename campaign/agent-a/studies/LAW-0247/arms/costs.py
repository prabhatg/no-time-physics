"""Exact, preregistered worst-cell bound. Raw decimal displays use loose directed brackets."""
from fractions import Fraction as F
from math import ceil
import z3 as z
from flint import arb,ctx

print('Z3',z.get_version_string())
def solve(name,s,expected):
    s.set(timeout=15000)
    out=s.check()
    print(name,out)
    assert out==expected
    if out==z.sat:
        print('witness',sorted((str(d),str(s.model()[d])) for d in s.model().decls()))

# Imply both nearest integer errors <1/16 for a wrong signed frequency.
# Condition |q-r'p| < (1+17/12)/16 + 1/(204*6). Enumerate integer p, permit any q.
r,p,q=z.Real('r'),z.Int('p'),z.Int('q')
s=z.Solver()
s.add(r>=z.Q(24,17),r<=z.Q(17,12))
for i in (-2,-1,1,2):
    s.add(z.Implies(p==i,z.Abs(q-r*i)<(1+z.Q(17,12))/16+z.Q(1,204*6)))
s.add(z.Or(*[p==i for i in (-2,-1,1,2)]))
solve('double alias obstruction',s,z.unsat)

# Finite label order, independent rival calibration.
l,h=z.Reals('l h')
s=z.Solver()
s.add(24<17*l,12*l<17,24<17*h,12*h<17,h-l>=z.Q(1,204))
solve('order width violation',s,z.unsat)
# Outside the bandwidth take a rational period ratio 41/29 inside the bracket.
s=z.Solver()
s.add(p==29,q==41,24*p<17*q,12*q<17*p)
solve('higher common temporal alias',s,z.sat)
# Same order, path ratio changed by an altered propagation speed.
b,v=z.Reals('B v')
s=z.Solver()
s.add(b==z.Q(41,58),v==z.Q(1,2),24*v<17*b,12*b<17*v,b!=z.Q(41,29))
solve('unequal speed geometry',s,z.sat)
# Pointwise thinning witness two raw density values, one retained mean.
a,b=z.Reals('retain_lo retain_hi')
s=z.Solver()
s.add(0<a,a<=1,0<b,b<=1,a*9==10*b,a==1)
solve('adaptive thinning',s,z.sat)
# Finite field response does not permit a global sign flip in the chord bound.
t=z.Real('t')
s=z.Solver()
s.add(t>=z.Q(24,17)/2,t<=z.Q(17,12)/2, t-t**3/6<=z.Q(3,5))
solve('weak second-arm chord',s,z.unsat)

e=F('7.65e-29')
n=27
G=(n+1)**2
L=F(24,17)
U=F(17,12)
assert U-L==F(1,204)
assert n*U < 39 and 13*L>17
assert F(1,2)-F(1,2)**3/6>F(2,5) and F(5,6)>F(4,5)
assert F(13,6)+F(1,16) < 3 and F(1,2)*F(7,44)>F(1,16)
assert (1-3*e)**4>F(1,2) and (1+3*e)**4 < 2*(1-3*e)**4
B=2*39**4
lead=6*e*F(2,5)*F(3,5)**4*F(4,5)**3*(F(2,5)*F(1,8))**9
tail=2*2*7*(3*e)**2*39**4
assert 6+4*3*e+(3*e)**2<7
gap=lead-tail
assert gap>F("2.37945e-41")
# Exploratory multiplicative cell drift, including an independent reference drift.
drift=F("1e-49")
assert gap-4*B*drift/(1-drift)>F("2.19e-41")
prob=gap/(1+B)**2
tol=prob/4
M=ceil(F(13,2)/tol**2)
assert 2*M*tol**2>=13
# Exponential tail certified via exp(13)>2.7^13 and e>2.7.
assert 2*G*F(10,27)**13<F(1,100)
loss=F(99,100)**(4*n)
mu=F('.802')
minmean=mu*(1-3*e)**4
budget=2*G*(1+M/minmean)/loss
for name,val in [('linear coefficient bound',lead),('nonlinear allowance',tail),('S gap',gap),
                 ('binomial gap',prob),('per-cell total threshold (rounded display)',M),
                 ('complete probability',loss),('conditional sufficient mean launches',budget)]:
    print(name,'%.9g'%float(val))

ctx.prec=160
def lower(name,v,lo):
    assert v>arb(lo)
    print('Arb lower',name,lo)
ea=arb('7.65e-29')
assert 4+6*e+4*e**2+e**3 < F('4.01')
assert F('4.01')**2/(2*(1-F('4.01')*e)) < F('8.05')
needed=arb('.98')*arb(99).log()/(arb('8.05')*ea**2)
lower('flat tags',needed,'9.55e55')
lower('complete records',needed/(arb('.802')*(arb(17)/12*27)**4),'5.56e49')
lower('mean launch bound for complete-only use',needed/(arb('.802')*(arb(17)/12*27)**4)/arb('.99')**108,'1.64e50')
lower('tag energy exposure J conditional',needed*(1-ea)**4*arb('1.054e-34')/arb('9.3e-12'),'1.08e33')
