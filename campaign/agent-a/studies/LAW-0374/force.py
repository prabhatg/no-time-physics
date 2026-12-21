"""Mass-gradient / force consistency test. Run with python -B force.py."""
from flint import arb as R, ctx
ctx.prec = 180
one = R(1)
lam = R(2)/9
a_data = {
    "Ti": ("47.9", 22), "Pt": ("195.1", 78), "V": ("50.9", 23),
    "Al": ("27", 13), "Rh": ("102.9", 45), "Be": ("9", 4),
    "O": ("16", 8), "Mg": ("24", 12), "Si": ("28", 14),
    "Fe": ("56", 26), "S": ("32", 16), "Ca": ("40", 20), "Ni": ("58", 28)}
weights = {
    "TiAlloy": dict(Ti=90, Al=6, V=4), "PtAlloy": dict(Pt=90, Rh=10),
    "Earth": dict(O=3000, Mg=1540, Si=1450, Fe=3190, Al=159, S=211, Ca=171, Ni=182),
    "Core": dict(O=100, Si=100, Fe=8530, S=645, Ni=521),
    "Silicate": dict(O=4400, Mg=2280, Si=2100, Fe=630, Al=235, S=3, Ca=253, Ni=20)}
Ti, Pt = "TiAlloy", "PtAlloy"


def charges(A, Z, surf):
    a = R(A)
    z = Z/a
    y = 1-2*z
    r = a**(one/3)
    c = Z*(Z-1)/(a*r)
    return (R(".093")-surf*R(".036")/r-R(".020")*y*y-R(".00014")*c,
            R(".0017")*y, R(".00055")*z, R(".0001")*(-R("1.4")+R("8.2")*z+R("7.7")*c))


def table(surf=one):
    t = {k: charges(a, z, surf) for k, (a, z) in a_data.items()}
    for name, w in weights.items():
        t[name] = tuple(sum(v*t[k][j] for k, v in w.items())/sum(w.values())
                        for j in range(4))
    return t


def slope(t, k, g=lam, photon=R(0)):
    return g+(1-g)*sum(t[k][:3])+photon*t[k][3]


def out(label, *values):
    print(label, *(x.str(14) for x in values))


t0 = table()
print("material Qhat Qdelta Qme Qem q")
for k in t0:
    out(k, *t0[k], slope(t0, k))

stat, sys, centre = R("2.3e-15"), R("1.5e-15"), -R("1.5e-15")
bound = -centre+R("1.96")*stat+sys
quad = -centre+R("1.96")*(stat**2+sys**2).sqrt()
out("absolute negative endpoint (linear, quadrature)", bound, quad)


def response(t=t0, src="Earth", a=Ti, b=Pt, g=lam, photon=R(0)):
    s, u, v = [slope(t, k, g, photon) for k in (src, a, b)]
    return s, u-v, 2*s*(u-v), s*(u+v)


def eta(d, k, h):
    return d*d*k/(1+d*d*h)


def test(label, model, cap=bound):
    s, diff, k, h = model
    assert k < 0 and h > 0 and -k > cap*h
    d = (cap/(-k-cap*h)).sqrt()
    assert (eta(d, k, h)+cap).contains(0)
    assert d > (cap/(-k)).sqrt()
    assert d/(cap/(-k)).sqrt()-1 < R("1e-11")
    out(label, s, diff, k, h, d)
    return d


print("source q_source Delta_q eta_numerator/d^2 denominator_shift/d^2 |d|_max")
s, diff, k, h = response()
dmax = test("Earth", response())
test("quadrature", response(), quad)
for name in ("Core", "Silicate", "Fe", "O"):
    test(name, response(src=name))
test("pure", response(a="Ti", b="Pt"))
for factor in ["0.5", "1.5"]:
    test("surface x"+factor, response(table(R(factor))))
for val in ["1e-6", "1e-5"]:
    x = R(val)
    assert eta(x, k, h).overlaps(eta(-x, k, h))
    assert (abs(eta(x, k, h)) < bound) == (val == "1e-6")
    out("d="+val+" eta", eta(x, k, h))
out("mean scalar enhancement at ceiling", h*dmax**2)
out("scalar potential slope per bare potential", 2*s*dmax**2)
grad = 2*s*dmax**2/(1+h*dmax**2)
assert (grad*diff+bound).contains(0)
out("slopes per pair potential: sigma Ti/Pt me/Lambda me/Si vib/el",
    grad, grad*diff, grad*(1-lam), grad*(1-slope(t0, "Si")), grad*(1-slope(t0, "Si"))/2)
for name in t0:
    assert slope(t0, name, g=one).contains(1)
assert response(g=one)[2].contains(0)
em = -diff/(t0[Ti][3]-t0[Pt][3])
assert response(photon=em)[2].contains(0)
other = response(a="Be", photon=em)
assert not other[2].contains(0)
out("pair blind: photon slope; Earth q; Be-TiAlloy eta numerator/d^2", em, other[0], other[2])
S = sum(t0["Earth"][:3])
g0 = -S/(1-S)
assert response(g=g0)[2].contains(0)
iron = response(src="Fe", g=g0)
assert not iron[2].contains(0)
out("source blind: Lambda slope; Ti-Pt Delta_q; Fe q; Fe eta numerator/d^2",
    g0, iron[1], iron[0], iron[2])

# Exploratory, added after the preplanned runs. DD (1007.2792) Eqs. 49-50.
print("post-plan correlated central binding input")
for factor in (R(5)/7, R(9)/7):
    t = table(factor)
    for name, (qm, *rest) in t.items():
        t[name] = (qm+(factor-1)*R(".045"), *rest)
    test("central x"+factor.str(6), response(t))
