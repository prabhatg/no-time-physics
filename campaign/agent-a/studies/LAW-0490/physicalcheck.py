"""Independent lifetime checks. Run with python3 physicalcheck.py. Sources in physical-audit.md."""
from math import hypot, sqrt, erfc, log, exp, expm1, isclose

gamma, sgamma = 29.327, 0.004
# Table I, us. Lifetime after division by gamma carries its published total error.
plus, minus = (2.1966, .0020), (2.1948, .0010)
rest = (2.1969803, .0000022)
capture = (2.196998, .000031)
for lab, (flight, _) in zip([64.419, 64.368], [plus, minus]):
    assert round(lab/gamma, 4) == flight

# Undo MuCap's use of the positive rate in its capture estimate (Eq. 5-8).
rate = 455170.05 + 714.9 - 718
sr = sqrt(5.4**2 + 5.1**2 - .46**2 + 7**2)
proxy = 1e6/rate, 1e6*sr/rate**2
print("MuCap sensitivity (us)", proxy, "theory alone (ps)", 1e12*7/rate**2)

def score(label, flight, reference):
    x, sx = flight
    y, sy = reference
    z = (x-y)/hypot(sx, sy)
    p = erfc(abs(z)/sqrt(2))
    r = y/x
    print(label, "z(tau), p, p*5 capped, rate ratio, delta",
          z, p, min(1,5*p), r, log(r)/log(gamma))
    return z

assert abs(score("positive", plus, rest)) < 2
for label, ref in [("CPT", rest), ("legacy", capture), ("rate proxy", proxy)]:
    assert 2 < abs(score("negative "+label, minus, ref)) < 2.576

# Gamma as a fully common mode already contained in the total variance.
x, sx = plus
y, sy = minus
cov = x*y*(sgamma/gamma)**2
for c in [0., cov]:
    print("charge difference z", (x-y)/sqrt(sx*sx+sy*sy-2*c))
print("maximum charge contrast |z| over correlations", abs(x-y)/abs(sx-sy))
assert abs(x-y) < 2*abs(sx-sy)

# Multiplicative loss or acceptance trend sufficient to reproduce apparent slopes.
tau_obs = y*gamma*1e-6
for exponent in [0, -1]:
    tau = rest[0]*1e-6*gamma**(1-exponent)
    h = 1/tau_obs - 1/tau
    print("delta, tau (us), equivalent loss /s, fraction lost by observed tau",
          exponent, tau*1e6, h, -expm1(-h*tau_obs))
    for u in [0, .5, 1, 2, 5]:
        t = u*tau_obs
        assert isclose(exp(-t/tau)*exp(-h*t), exp(-u), abs_tol=1e-12)

# Slow kaons at nominal centre of mass vs Fermilab low momentum edge.
mass = .497583  # GeV
gslow = 1.020/(2*mass)
gfast_min = hypot(1, 100/mass)
print("kaons z, nominal minimum boost ratio",
      (89.20-89.562)/sqrt(.44**2+.029**2+.043**2), gfast_min/gslow)
assert gfast_min/gslow > 196
