"""Synthetic torsion screen. SI units. Run python -B bench.py."""
from flint import arb as A, acb as C, ctx

ctx.prec = 160
pi = A.pi()
G, kg, m, b = map(A, ("6.67430e-11", "50", ".005", ".040"))
d = A("1e-6")
radii = (A(".4"), A(".6"))
kappa, quality, inertia = A("2.34e-9"), A(5000), A("4e-5")
omega0 = (kappa/inertia).sqrt()
live = A("1e6")
kb, temp, c = A("1.380649e-23"), A(300), A(299792458)
freqs = (A(".0008"), A(".0016"))
targets, sources = ("Al", "Ti", "Si"), ("W", "Cu")
materials = {"W": ("184", 74, 19300), "Al": ("27", 13, 2700),
             "Ti": ("47.9", 22, 4500), "Si": ("28", 14, 2330),
             "Pt": ("195.1", 78, 21450), "Cu": ("63.55", 29, 8960)}


def show(name, *vals):
    print(name, *(x.str(8) for x in vals))


def atom(a, z, rho):
    a = A(a)
    y = 1-2*z/a
    t = a**(A(1)/3)
    s = (A(".093")-A(".036")/t-A(".020")*y**2-A(".00014")*z*(z-1)/(a*t)
         + A(".0017")*y+A(".00055")*z/a)
    return (2+7*s)/9, (3/(4*pi*rho))**(A(1)/3)


data = {k: atom(*v) for k, v in materials.items()}


def rad(k, mass):
    return data[k][1]*mass**(A(1)/3)


def effective(k, mass, mu):
    x = rad(k, mass)*mu
    return data[k][0]*(3*(x*x.cosh()-x.sinh())/x**3 if mu != 0 else 1)


def delta(k, mass, mu):
    ref = "Al" if mass == kg else "Pt"
    return effective(k, mass, mu)-effective(ref, mass, mu)


def harmonic(r, mu, n=1, side=1):
    def arc(x, analytic):
        dist = (r*r+b*b-2*r*b*side*x.sin()).sqrt(analytic=analytic)
        z = mu*dist
        weight = x.cos() if n == 1 else (2*x).sin()
        return x.cos()*weight*(1+z)*(-z).exp()/dist**3

    result = C.integral(arc, 0, 2*pi, rel_tol=A("1e-24"), abs_tol=A("1e-46"))
    assert result.imag.contains(0)
    val = G*kg*m*b*r*result.real/pi
    assert val*side > 0 if n == 2 else val > 0
    assert val.rad() < abs(val)*A("1e-15")
    return val


def noise(freq):
    return (4*kb*temp*kappa/(2*pi*freq*quality*live)).sqrt()


for k in materials:
    show(k+" q and radii at 5 g and 50 kg", data[k][0], rad(k, m), rad(k, kg))
assert radii[0]-b > rad("Al", kg)+rad("Si", m)
show("f0 and floor in Nm at both frequencies", omega0/(2*pi), *map(noise, freqs))
show("24 entries live days and heat J at 0.1 W", 24*live/86400, 24*live*A(".1"))
for freq in freqs:
    w = 2*pi*freq
    loss = kappa/quality
    resp = ((kappa-inertia*w*w)**2+loss**2).sqrt()
    show("Hz, omegaRmax/c, thermal angle, signal gain rad/Nm", freq, w*radii[1]/c,
         noise(freq)/resp, 1/resp)
    for r in radii:
        i = 2*kg*r*r + A(2)/5*kg*(rad("Al", kg)**2+rad("W", kg)**2)
        show("R, W-Al kinetic J, angular momentum, radial N per source, weight N",
             r, i*w*w/2, i*w, kg*r*w*w, kg*A("9.81"))

for k, mass in [(i, kg) for i in sources]+[(i, m) for i in targets]:
    assert delta(k, mass, A(0))*delta(k, mass, A(100)) < 0
    lo, hi = A(0), A(100)
    for _ in range(46):
        x = (lo+hi)/2
        test = delta(k, mass, x)*delta(k, mass, A(0))
        assert test < 0 or test > 0
        if test > 0:
            lo = x
        else:
            hi = x
    show("bracketed zero in m: "+k, 1/lo.union(hi))

top = A(0)
singlet = A(0)
floor = noise(freqs[1])
store = {}
for r in radii:
    newton = harmonic(r, A(0))
    n2 = 4*harmonic(r, A(0), 2)
    assert harmonic(r, A(0), 1, -1).overlaps(newton)
    assert (-4*harmonic(r, A(0), 2, -1)).overlaps(n2)
    show("R, N1 per mismatch product, N1 mismatched, trim, N2", r, newton,
         newton*A("1e-11"), newton*A("1e-4"), n2)
    for text in ("inf", "1", ".30", ".10", ".03", ".01"):
        mu = A(0) if text == "inf" else 1/A(text)
        t = [delta(k, m, mu) for k in targets]
        s = [delta(k, kg, mu) for k in sources]
        h = harmonic(r, mu)
        assert h.overlaps(harmonic(r, mu, 1, -1))
        assert delta("Al", kg, mu).contains(0) and delta("Pt", m, mu).contains(0)
        torques = [[2*d*d*h*a*q for q in s] for a in t]
        for i in range(3):
            for j in range(i):
                assert (torques[i][0]*torques[j][1]-torques[i][1]*torques[j][0]).contains(0)
        pred = torques[0][1]*torques[2][0]/torques[0][0]
        assert pred.overlaps(torques[2][1])
        if r < A(".5"):
            store[text] = pred
            show("lambda "+text+" contrasts Al Ti Si W Cu", *t, *s)
        else:
            assert not store[text].overlaps(pred)
            show("lambda "+text+" moved Si-Cu / fixed geometry prediction", pred/store[text])
        vals = [v for row in torques for v in row]
        best = max(map(abs, vals))
        solo = max(abs(2*d*d*h*a*effective(k, kg, mu)) for a in t for k in sources)
        top, singlet = max(top, best), max(singlet, solo)
        show("Nm Al-W Al-Cu Ti-W Ti-Cu Si-W Si-Cu", *vals)
        show("best d3, compare one source Nm, tolerable mismatch product, N2 leakage",
             d*(3*floor/best).sqrt(), solo, best/newton, best/n2)
        if r < A(".5") and text in ("inf", ".10"):
            show("Al-W divided by gradient-only torque", torques[0][0]/(2*d*d*h*
                 delta("Al", m, A(0))*delta("W", kg, A(0))))
assert top < singlet < floor
show("best torque, acceleration, one-sided best, required years for 3 sigma",
     top, top/(m*b), singlet, live*(3*floor/top)**2/A("31557600"))
pressure = 4*A("5.670374419e-8")*temp**3*A("1e-6")/c
thermal = pressure*A(".1")*A("1e-4")*b
show("absorbed thermal torque at 1 microkelvin, tolerable K", thermal, A("1e-6")*top/thermal)

# Exploratory diagnostics. Same spatial profiles as above, universal unit charge.
for length in (".1", ".3"):
    mu = 1/A(length)
    t = effective("Al", m, mu)/data["Al"][0] - effective("Pt", m, mu)/data["Pt"][0]
    s = effective("W", kg, mu)/data["W"][0] - effective("Al", kg, mu)/data["Al"][0]
    universal = 2*d*d*harmonic(radii[0], mu)*s*t
    assert universal < 0
    show("universal q=1, range "+length+" Al-W torque Nm", universal)
n2 = 4*harmonic(radii[0], A(0), 2)
for freq in freqs:
    w = 4*pi*freq
    amp = n2/((kappa-inertia*w*w)**2+(kappa/quality)**2).sqrt()
    show("f, passive second harmonic angle, loss W", freq, amp, w*kappa*amp**2/(2*quality))
