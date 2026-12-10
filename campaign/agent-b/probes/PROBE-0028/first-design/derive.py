"""Agent B · scratch derivation for the PROBE-0028 design (no measured value used).
Which factor of a light-drag reading depends on the invariant speed C of the rule that composes the medium's motion
with the signal inside it?  kappa = (c/C)^2; the claim under test is kappa = 1 for every medium.
Exact composition  u = (u' + v)/(1 + u' v/C^2)  with a dispersive index, checked against first-order formulas."""
from decimal import Decimal as mpf, getcontext
getcontext().prec = 60
sqrt = lambda x: x.sqrt()
c = mpf(1)

def n_of(w, a, b):            # toy normal dispersion in angular frequency: n = a + b w^2
    return a + b * w * w

def fluid(kappa, v, a, b, w=mpf(1), L=mpf(1)):
    """Fluid in a fixed tube of length L; the lab frequency w is fixed by the resting windows.  Returns t(against) - t(with)."""
    out = []
    for s in (+1, -1):
        u = c / n_of(w, a, b)
        for _ in range(60):   # medium-frame frequency w' = gamma (w - k v), k = w/u_lab: solve self-consistently
            g = 1 / sqrt(1 - kappa * v * v / c**2)
            wp = g * (w - (w / u) * s * v)
            up = c / n_of(wp, a, b)
            u = (up + s * v) / (1 + kappa * up * s * v / c**2)
        out.append(L / u)
    return out[1] - out[0]

def rod(kappa, v, a, b, w=mpf(1), ell=mpf(1)):
    """Rod of rest length ell moving at v with its own faces; lab light of frequency w enters from vacuum.
    Returns the delay against vacuum over the same lab distance, minus the delay at rest."""
    def delay(vv):
        g = 1 / sqrt(1 - kappa * vv * vv / c**2)
        wp = g * w * (1 - vv / c)                 # first-order vacuum Doppler into the rod frame
        up = c / n_of(wp, a, b)
        u = (up + vv) / (1 + kappa * up * vv / c**2)
        length = ell / g
        t = length / (u - vv); x = u * t
        return t - x / c
    return delay(v) - delay(mpf(0))

a, b, w = mpf("1.30"), mpf("0.03"), mpf(1)        # n = 1.33, w dn/dw = 0.06, i.e. lambda dn/dlambda = -0.06
n = n_of(w, a, b); ldn = -2 * b * w * w            # lambda dn/dlambda = -w dn/dw
v = mpf("1e-12")
print("toy medium: n = %s, lambda dn/dlambda = %s; standard library decimal arithmetic, 60 digits" % (n, ldn))
for kappa in (mpf(1), mpf("0.9"), mpf("1.2"), mpf(0), n * n):
    f_num = fluid(kappa, v, a, b) / (2 * v / c**2)
    f_formula = n * n - kappa - n * ldn
    r_num = rod(kappa, v, a, b) / (v / c**2)
    r_formula = -(n - kappa - ldn)
    print("kappa %-6s fluid: exact %.9f first-order n^2 - kappa - n*l*dn/dl = %.9f | rod: exact %.9f first-order -(n - kappa - l*dn/dl) = %.9f"
          % (str(kappa)[:6], f_num, f_formula, r_num, r_formula))

print("\nIllustrative media (round textbook numbers, NOT the calibration to be frozen): what would imitate kappa = 1.01?")
print("%-22s %-7s %-9s %-9s %-11s %-13s %-13s" % ("medium, class", "n", "l dn/dl", "A(k=1)", "dlnA/dk", "flow scale", "index shift"))
for name, cls, n_, ldn_ in (("water, fluid", "fluid", 1.333, -0.019), ("fused silica, disc", "fluid", 1.457, -0.019), ("flint glass, rod", "rod", 1.62, -0.05), ("quartz, rod", "rod", 1.544, -0.02)):
    A = (n_ * n_ - 1 - n_ * ldn_) if cls == "fluid" else (n_ - 1 - ldn_)
    dA_dn = 2 * n_ - ldn_ if cls == "fluid" else 1.0
    print("%-22s %-7.3f %-9.3f %-9.4f %-11.3f %-13s %-13s" % (name, n_, ldn_, A, -1 / A, "%+.2f%%" % (100 * -0.01 / A), "%+.4f" % (-0.01 / dA_dn)))
print("\nthe count-rapidity exponent of PROBE-0027 does not appear: with the medium's speed measured by rulers and a clock, the drag depends on kappa only")
