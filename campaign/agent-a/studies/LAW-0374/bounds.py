"""Finite-range screens. Run python -B bounds.py next to force.py."""
import io
import runpy
from contextlib import redirect_stdout
from pathlib import Path
from flint import arb as R, ctx

p = Path(__file__).resolve().with_name("force.py")
if not p.exists():  # initial independent workspace
    p = p.parent.parent/"force374"/"force.py"
with redirect_stdout(io.StringIO()):
    f = runpy.run_path(str(p))
ctx.prec = 180
q = {k: f["slope"](f["t0"], k) for k in f["t0"]}
d2 = R("1e-12")
Earth = q["Earth"]
micro = q["TiAlloy"], q["PtAlloy"]
ew = q["Be"], q["Ti"]
RE, RC, RS, AU = map(R, ("6371", "3480", "695700", "149597870.7"))
core = R(".325")
v = (RC/RE)**3
weight = core*q["Core"]/(core*q["Core"]+(1-core)*q["Silicate"])
bm = f["bound"]
be = (R("1.96")*R("1.8")-R(".3"))*R("1e-13")
bs = (R("1.96")*R("4.7")+R("3.1"))*R("1e-13")
bc = (R("1.96")*R("2.3")-R("2.1"))*R("1e-5")


def pr(label, *xs):
    print(label, *(x.str(9) for x in xs))


def sphere(rad, r, length):
    if length is None:
        return R(1)
    x, y = rad/length, r/length
    point = (1+y)*(-y).exp()
    direct = 3*(x*x.cosh()-x.sinh())/x**3 * point
    stable = 3*((x-1)*(x-y).exp()+(x+1)*(-x-y).exp())*(1+y)/(2*x**3)
    assert stable.overlaps(direct) and stable > point and stable < 1
    return stable


def layer(h, length):
    a = sphere(RE, RE+h, length)
    b = sphere(RC, RE+h, length)
    mix = weight*b+(1-weight)*(a-v*b)/(1-v)
    if length is None:
        assert mix.contains(1)
    else:
        assert b < mix and mix < a
    return mix


def pair(s, ab, cap):
    a, b = ab
    k, u = 2*s*(a-b), s*(a+b)
    m = (cap/(-k-cap*u)).sqrt()
    y = k*d2/(1+u*d2)
    assert (k*m*m/(1+u*m*m)+cap).contains(0)
    assert (y/(a-b)-2*s*d2/(1+u*d2)).contains(0)
    assert y < 0 and y > -cap
    return m, y


pr("negative endpoint magnitudes M EW Earth EW Sun Cassini", bm, be, bs, bc)
pr("core charge share, Be minus Ti", weight, ew[0]-ew[1])
print("km Tmicro Tground Tuniform Tpoint dmaxMicro etaMicro(1e-6) [dmaxEW etaEW(1e-6)]")
prev = R(2)
for n in (None, 100000, 10000, 3000, 1000, 300, 100, 30):
    L = R(n) if n else None
    a, b = layer(710, L), layer(0, L)
    pt = R(1) if not L else (1+(RE+710)/L)*(-(RE+710)/L).exp()
    assert a < prev
    prev = a
    x = pair(a*Earth, micro, bm)
    if L:
        assert a < b
    else:
        assert x[0].overlaps(f["dmax"])
    y = pair(b*Earth, ew, be) if not n or n > 1000 else ()
    pr(str(n or "inf"), a, b, sphere(RE, RE+710, L), pt, *x, *y)
assert prev < R("1e-10")
print("lambda/AU qSun TSun dmaxEW etaEW(1e-6) dmaxCassini gamma-1(1e-6)")
for n in ("inf", "10", "1", "0.1"):
    t = sphere(RS, AU, None if n == "inf" else R(n)*AU)
    for val in (".26", ".30"):
        s = R(val)*t
        u = 2*s*Earth
        m = (bc/(u*(2-bc))).sqrt()
        assert (2*u*m*m/(1+u*m*m)-bc).contains(0)
        y = -2*u*d2/(1+u*d2)
        assert y < 0 and y > -bc
        pr(n, R(val), t, *pair(s, ew, bs), m, y)
palpha = 2*q["Pt"]**2
pr("Pt alpha/d^2 d_at_alpha1 alpha(1e-6)", palpha, 1/palpha.sqrt(), palpha*d2)

# Exploratory Rot-Wash recast after planned screens. Use the B shape only.
def atom(a, z):
    return f["slope"]({0: f["charges"](a, z, R(1))}, 0)


cu, src = atom("63.55", 29), atom("238", 92)
pb = (9200*atom("207.2", 82)+775*atom("121.76", 51)+25*atom("118.71", 50))/10000
br = (R("1.96")*R("2.8")-1)*R("1e-13")/R("9.2e-5")
pr("exploratory Cu-PbAlloy, U, negative acceleration ratio endpoint", cu-pb, src, br)
for L, shape in ((".01", "1.23e-8"), (".05", "5.45e-5"),
                 (".1", "2.47e-4"), ("1", "9.19e-4"), ("10", "9.48e-4")):
    transfer = R(shape)/R("9.49e-4")
    k = 2*(cu-pb)*src*transfer
    assert k < 0 and k*d2 > -br
    pr("Rot-Wash m "+L+" shape dmax ratio(1e-6)", transfer, (br/(-k)).sqrt(), k*d2)
