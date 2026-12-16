from flint import arb as a,ctx
import z3 as z
ctx.prec=170
pi=a.pi()
B=a(2)/7+a(1)/9
Z=a(15)/4
C0=3/(2*pi*a.const_catalan())
L0=16*a.const_catalan()*Z/(pi**3*a(4).zeta())
raw=C0*196/135*a(2).zeta()/a(3).zeta()
mix=C0*196/135*(a(2)/5+a(1)/11)/B
def row(*xs): print(*[x.str(10) if isinstance(x,a) else x for x in xs])
row('lambda0, raw, mixed, calibrated one-step weight',L0,raw,mix,1/(2*pi*mix))
g=a(3)/4
K=2*C0/(4*Z*B)*a(3)/2*((2**(3+g)-1)/(3+g))**2/2**g
E=pi**2*K/(1+g)*(1-2**(-1-g))
P=2**(1+g)/(a(7)/2*B)
M=10531
row('K, Ebin constant, support mass constant, occupation ratio',K,E,P,P*M/E)
d=a(1)/100
def bounds(L,j):
    s=a(2)**(-j)
    r=(2*s).sqrt()
    T=L/r
    disc=a(3).zeta()*(3+(1+6*T**2).log())
    var=1/(L0*r*T**4)+(2*pi*a(3).sqrt()*raw+8*pi*a(3).sqrt()*disc*196/135)/(L0*T**2)
    bias=(1+d)*var/d**2
    occ=P*bias*M/E
    loss=8*2**g/(4*pi**2*K)*(M*E*P*bias).sqrt()
    return var,bias,occ,loss
row('L j ordinary CV² cap, site error cap, error conditional on bin hit, fraction of weighted mass at risk')
for L in [10**4,10**6,10**8]:
    for j in [1,4,16,64]:
        row(L,j,*bounds(L,j))
assert bounds(10**8,1)[-1]<a('.02')
# Unknown independent visibility eta, density ratio rival
r,e=z.Reals('r e')
s=z.Solver()
s.add(r==z.Q(1,2),e==z.Q(1,8),e==r**3)
assert s.check()==z.sat
print("density rival",s.model())
s=z.Solver()
x,t=z.Reals('x t')
s.add(x>0,t>=z.Q(99,100),t<=z.Q(101,100),x**3*t==1,
      z.Or(x<=z.Q(9966,10000),x>=z.Q(10034,10000)))
assert s.check()==z.unsat
print("inversion bound",s.check())
