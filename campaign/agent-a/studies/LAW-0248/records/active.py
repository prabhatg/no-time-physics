"""Two-probe phase test. Arb bounds with no binary floating-point inputs."""
from flint import arb, ctx
import z3 as z

ctx.prec = 320

def check(name, expected, *conditions):
    s = z.Solver()
    s.add(*conditions)
    verdict = s.check()
    assert str(verdict) == expected
    print(name, verdict)

a, b, x, y, e1, e2 = z.Reals("a b x y e1 e2")
t = z.Int("j")
F = lambda j: a + b*j
check("affine null", "unsat", t>=1, F(t-1)+F(t+1)!=2*F(t))
# sin(u), sin(u+2) have sum of squares 1−cos(2u+2)cos(2),
# replacing cos(2u+2) by x, cos(2) by y, sin^2 values by e1,e2
check("both gates hidden with phase locked", "unsat", x>=-1, x<=1, y>=-z.Q(417,1000),
      y<=0, e1+e2==1-x*y, e1<z.Q(2915,10000), e2<z.Q(2915,10000))
check("arbitrary two-gate phase error", "sat", x==1, y==-2, e1==-1, e2==2,
      x+e1==0, y+e2==0)
# In units of A one-way light time compare two B paths, each giving r=41/29.
check("different speeds match order", "sat", a==z.Q(41,29), b==z.Q(41,58),
      a!=b, a==2*b, 17*a>24, 12*a<17)
check("common speed pins length ratio", "unsat", a!=b, x>0, a*x==b*x)
eps = arb("7.65e-29")
q = arb.pi()*2*3633/155
eta = arb(199)/200
rho = eta**3
assert -arb("0.417") < arb(2).cos() < 0
d = 4*q*eps*arb(1).sin()**2 * arb(".2915").sqrt()
dhi = 4*q*eps*arb(1).sin()**2
assert dhi*100 < arb("1e-20")
def out(name, val):
    print(name, val.str(14))
out('frequency ratio', q)
out('max gate |phase| guaranteed at least', d)
out('gate phase upper', dhi)
out('positive control phi=0 first gate', dhi*arb(2).sin())
out('flat single photon transmission',rho)
def score(n):
    win = rho**(2*n)*(n*d/2).sin()**2
    # conservative integer block budget, both gates
    pairs = (arb(100).log()/win).ceil()
    assert pairs.is_exact()
    assert pairs*win>=arb(100).log()
    return 4*n*pairs, pairs, win

opt = min(range(1,101), key=lambda n:score(n)[0])
assert all(score(opt)[0]<score(n)[0] for n in range(1,101) if n!=opt)
print('best bounded packet size',opt)
for n in [1,opt]:
    photons,pairs,win=score(n)
    print('N',n)
    out('success lower per paired shot',win)
    out('no-loss per probe',rho**(2*n))
    out('paired trials',pairs)
    out('photons',photons)
    out('signal photon energy J',photons*arb('6.62607015e-34')*299792458/arb('1.55e-6'))
    out('ideal false dark per probe sufficient',arb('.01')/(2*pairs))
    out('prior expected tag bound / photons',arb('9.55e55')/photons)
out('gain vs one entangled pair (N=1)', score(1)[0]/score(opt)[0])
floor = arb('.98')**2*(1-rho)/(rho*(2*q*eps)**2)
out('parallel photons necessary at least',floor)
out('achievable budget / floor',score(opt)[0]/floor)
out('single phase benchmark 15.8 FI per photon, unit SNR photons',1/(arb('15.8')*d**2))
# Exploratory calibration transfers and aliases
Y = 200 * arb("750e-12")
out("one detector model dark over 750 ps",1-(-Y).exp())
out("relative to sufficient budget if indistinguishable",(1-(-Y).exp())*2*score(opt)[1]/arb(".01"))
out("photon equivalent phase noise gap",(1/arb("15.8").sqrt())/d)
out("alias amplitude", (1+arb.pi())*eps)
out("third echo ps",6*arb("36.33e-6")/299792458*10**12)
