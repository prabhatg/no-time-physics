"""Profile rank <= 1. Run python -B power.py. Synthetic signal design only."""
from flint import arb as R, ctx
from sympy import Poly, Rational as Q, cancel, symbols
ctx.prec = 192
t = symbols("t")
one = Q(1)
dref = Q("1e-6")
dmax = Q("2.43590215e-6")
earth = Q(".28533517")
solar = Q(".28")
swing = Q("1.65e-10")
# Printed values in LAW 0374 force.log. Rounding fixed before scoring.
be, ti, al = map(Q, (".28116975495033", ".28675752301669", ".28524611034903"))
bt, ba = be-ti, be-al
tp = Q("-.0022172735932053")
sr, yb = -Q(66899, 90000), Q(".003099")
ew = tuple(map(Q, ("1.8e-13", "4.7e-13", "1.3e-13", "4e-13")))
mi, opt, ys = Q("2.75e-15"), Q("5.2e-7"), Q("6.95")*Q("3e-9")
ms, tor, fut = Q("1e-17"), Q("2.4e-16"), Q("1e-19")/swing


def arb(q):
    return R(int(q.p))/int(q.q)


def out(key, *xs):
    print(key, *(x.str(9) for x in xs))


def profile(x, err, rho=Q(0)):
    rows = [(x[i], x[i+1], err[i], err[i+1]) for i in [0, 2]]
    obj = cancel(sum((y-t*z)**2/(b*b-2*t*rho*a*b+t*t*a*a)
                     for z, y, a, b in rows))
    poly = Poly(cancel(obj.diff(t)).as_numer_denom()[0], t)
    best = arb(sum((z/a)**2 for z, y, a, b in rows))  # vertical line
    if not poly.is_zero:
        for (l, u), _ in poly.intervals(eps=Q(1, 10**42)):
            p = arb(l).union(arb(u))
            val = R(0)
            for z, y, a, b in rows:
                num = arb(y)-p*arb(z)
                den = arb(b*b)-p*arb(2*rho*a*b)+p*p*arb(a*a)
                assert den > 0
                val += num*num/den
            best = best.min(val)
    assert best > 0 and best.rad() < best*R("1e-18")
    return best.sqrt()


def normal(x):
    return (x/R(2).sqrt()).erfc()/2


alpha = normal(R(5))
assert R("2.86e-7") < alpha < R("2.87e-7")
c = (-2*alpha.log()).sqrt()
u = R("3.09")
assert (1+u*u/2)*(-u*u/2).exp() < R(".05")
goal = c+u
assert goal > c > 5
factor = arb((dmax/dref)**2)
out("tail, cutoff, sufficient separation, unknown covariance sufficient", alpha, c, goal, 2*goal)
flip = (one, one, one, -one)
assert profile(flip, (one,)*4).overlaps(R(2).sqrt())


def evaluate(label, charges, err, source=solar, rho=Q(0)):
    a, b = charges
    x = tuple(2*dref*dref*k for k in (a*earth, a*source, b*earth, b*source))
    assert x[3] == x[1]*x[2]/x[0]  # held-out rank-one forecast
    alt = (*x[:3], -x[3])
    separation = profile(alt, err, rho)
    common = profile(flip, err, rho)
    pred = arb(dref)*(5/separation).sqrt()
    strong = arb(dref)*(goal/separation).sqrt()
    maxD = separation*factor
    out(label+" A5, A95, Dref, Dmax, d5, d95, NP upper power at dmax",
        5/common, goal/common, separation, maxD, pred, strong, normal(5-maxD))
    if label == "EW":
        assert maxD < 1
        out("original means at dref", *map(arb, x))
        out("held-out rank-two mean, residual at dmax", arb(alt[-1])*factor,
            arb(alt[-1]-x[-1])*factor)
    return maxD


for name, rho, source in (("EW", Q(0), solar), ("rho +.5", Q(1, 2), solar),
                          ("rho -.5", -Q(1, 2), solar), ("Sun .26", Q(0), Q(".26")),
                          ("Sun .30", Q(0), Q(".30"))):
    evaluate(name, (bt, ba), ew, source, rho)
for case in (("matched orbit + EW", (tp, bt), (mi, mi, *ew[:2])),
             ("matched orbit + Sr", (tp, sr), (mi, mi, opt, opt)),
             ("matched Sr + Yb", (sr, yb), (opt, opt, ys, ys)),
             ("better Earth only", (tp, bt), (ms, mi, tor, ew[1])),
             ("both sources future", (tp, bt), (ms, ms, tor, tor)),
             ("both clocks 1e-19", (sr, yb), (fut,)*4)):
    evaluate(*case)
for name, k in (("Sr", sr), ("Yb", yb)):
    peak = abs(arb(2*dmax*dmax*k*solar*swing))
    out(name+" annual amplitude at dmax and sigma for five", peak, peak/5)
uniform = profile(tuple(2*dmax*dmax*k for k in
                        (sr*earth, sr*solar, yb*earth, -yb*solar)), (one,)*4)
out("common clock amplitude sigma at dmax, 5 distance and 95% sufficient",
    uniform*arb(swing)/5, uniform*arb(swing)/goal)

# Tail checks and bounds accompanying the primary design.
z = R("1.64485")
assert normal(z) > R(".05") and normal(z+R(".00001")) < R(".05")
sep0 = profile(flip, ew)
out("EW A95 necessary lower, sufficient, robust sufficient",
    (5+z)/sep0, goal/sep0, 2*goal/sep0)
for name, a, b, err in (("EW", bt, ba, ew), ("future", tp, bt, (ms, ms, tor, tor))):
    alt = tuple(2*dref**2*y for y in (a*earth, a*solar, b*earth, -b*solar))
    sep = profile(alt, err)
    robust = arb(dref)*(2*goal/sep).sqrt()
    out(name+" robust sufficient d95", robust)
    if name == "future":
        assert robust < arb(dref)
    else:
        assert robust > arb(dmax)
        witness = alt[1]*alt[2]/alt[0]
        assert witness != alt[-1] and witness*alt[0] == alt[1]*alt[2]
        out("EW smaller independent errors factor for sufficient power at dmax",
            goal/(factor*sep))

# Exploratory amplified trajectory. Apply H to every matter charge.
h = Q("44.879895")
amp = Q("2.67568e-8")
ea, su = (u+h*(1-u) for u in (earth, solar))
xa = tuple(2*amp**2*(1-h)*u for u in (bt*ea, bt*su, ba*ea, -ba*su))
da = profile(xa, ew)
out("post-plan amplified D at its allowed ceiling, d5, sufficient d95",
    da, arb(amp)*(5/da).sqrt(), arb(amp)*(goal/da).sqrt())
