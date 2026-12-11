"""PROBE-0035 · loop geometry shared by apparatus and predictor (pure geometry, no dynamics).
A loop is a dict: kind (circle | deformed | eight | static), theta or omega target, amp, winding, tilt (rigid rotation
about the lab x axis, radians), reverse (bool).  path(loop) returns n(u) for u in [0, 1]."""
import math

def rot_x(b, v):
    c, s = math.cos(b), math.sin(b); return (v[0], c * v[1] - s * v[2], s * v[1] + c * v[2])

def theta_for_omega(omega, amp=0.0):
    # solid angle of theta(phi) = t0 + amp cos 2phi, one winding: integral of (1 - cos theta) dphi; solve for t0
    f = lambda t0: sum(1 - math.cos(t0 + amp * math.cos(2 * (k + 0.5) * 2 * math.pi / 4000)) for k in range(4000)) * 2 * math.pi / 4000 - omega
    lo, hi = 1e-6, math.pi - abs(amp) - 1e-6
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2

def path(loop):
    kind = loop["kind"]; w = loop.get("winding", 1); tilt = loop.get("tilt", 0.0); rev = loop.get("reverse", False)
    if kind == "static":
        n0 = rot_x(tilt, (math.sin(0.5), 0.0, math.cos(0.5))); return lambda u: n0
    amp = loop.get("amp", 0.0); t0 = theta_for_omega(loop["omega"], amp) if kind in ("circle", "deformed") else loop["theta"]
    def base(u):
        if kind == "eight":
            ph = 2 * math.pi * 2 * u if u < 0.5 else -2 * math.pi * (2 * u - 1)
            th = t0
        else:
            ph = 2 * math.pi * w * u; th = t0 + amp * math.cos(2 * ph)
        return (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
    f = (lambda u: base(1 - u)) if rev else base
    return lambda u: rot_x(tilt, f(u))

def solid_angle_intrinsic(p, n=6000):
    """Signed solid angle swept by the closed curve p, about the direction of its own mean (rotation invariant):
    sum of signed spherical triangles (reference, a, b) by the Van Oosterom-Strackee formula."""
    pts = [p(k / n) for k in range(n + 1)]
    c = [sum(q[i] for q in pts) for i in range(3)]; nc = math.sqrt(sum(x * x for x in c))
    if nc < 1e-9: c = [0.0, 0.0, 1.0]
    else: c = [x / nc for x in c]
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        cr = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        num = sum(ci * x for ci, x in zip(c, cr)); den = 1 + sum(x * y for x, y in zip(a, b)) + sum(x * y for x, y in zip(c, a)) + sum(x * y for x, y in zip(c, b))
        tot += 2 * math.atan2(num, den)
    return tot

def solid_angle_lab(p, n=6000):
    """Integral of (1 - cos theta_lab) d phi_lab about the lab z axis (the lab-referenced controller mimic)."""
    pts = [p(k / n) for k in range(n + 1)]; tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        pa, pb = math.atan2(a[1], a[0]), math.atan2(b[1], b[0]); d = (pb - pa + math.pi) % (2 * math.pi) - math.pi
        tot += (1 - (a[2] + b[2]) / 2) * d
    return tot

def winding(p, n=6000):
    pts = [p(k / n) for k in range(n + 1)]; c = [sum(q[i] for q in pts) for i in range(3)]; nc = math.sqrt(sum(x * x for x in c)) or 1.0; c = [x / nc for x in c]
    # winding about the loop's own mean direction
    e1 = (1.0, 0.0, 0.0) if abs(c[0]) < 0.9 else (0.0, 1.0, 0.0); d = sum(x * y for x, y in zip(e1, c)); e1 = [x - d * y for x, y in zip(e1, c)]; n1 = math.sqrt(sum(x * x for x in e1)); e1 = [x / n1 for x in e1]
    e2 = (c[1] * e1[2] - c[2] * e1[1], c[2] * e1[0] - c[0] * e1[2], c[0] * e1[1] - c[1] * e1[0]); tot = 0.0; prev = None
    for q in pts:
        a = math.atan2(sum(x * y for x, y in zip(q, e2)), sum(x * y for x, y in zip(q, e1)))
        if prev is not None: tot += (a - prev + math.pi) % (2 * math.pi) - math.pi
        prev = a
    return round(tot / (2 * math.pi))

def meridian_crossings(p, n=6000):
    """Signed crossings of the lab half-plane phi_lab = pi (x < 0, y changes sign), counted +1 when phi_lab increases:
    what a recorder would register.  The half-plane is opposite the loops' common starting point."""
    pts = [p(k / n) for k in range(n + 1)]; c = 0
    for a, b in zip(pts[:-1], pts[1:]):
        if a[0] < 0 and b[0] < 0 and a[1] > 0 >= b[1]: c += 1
        elif a[0] < 0 and b[0] < 0 and a[1] <= 0 < b[1]: c -= 1
    return c

def lab_projection_feature(p, n=6000):
    """Agent A's falsifiable lab-axis mimic: 2 pi w (1 - <n_z,lab>), with w the loop's winding and <n_z,lab> the mean lab-z
    projection along the loop.  It equals the solid angle for every circle about the lab axis and changes under rigid rotation."""
    pts = [p(k / n) for k in range(n)]; return 2 * math.pi * winding(p, n) * (1 - sum(q[2] for q in pts) / n)

# Declared equivalence (not a rival that the final phase can test): an additive controller kick weighted by
# (1 - cos theta_lab) d phi_lab equals the intrinsic solid angle for any loop that does not enclose the lab south pole,
# and differs from it by 4 pi when it does, which shifts the relative phase -2 dm Omega by a multiple of 2 pi.

def arc_length(p, n=6000):
    pts = [p(k / n) for k in range(n + 1)]
    return sum(math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b))) for a, b in zip(pts[:-1], pts[1:]))
