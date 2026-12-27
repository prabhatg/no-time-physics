"""LAW-0489 second evaluator. Written separately from machine.py: floating point, random cases,
a fixed spacetime with proper-time clocks in place of counted ticks, and boosts in three
space dimensions. Standard library only. Noise-level numbers are asserted, not printed."""
import math
import random

rng = random.Random(489)
TOL = 1e-9


def gam(v):
    return 1.0 / math.sqrt(1.0 - v * v)


class Line:
    """A worldline x = x0 + v t in a fixed spacetime whose clock reads proper time times f."""

    def __init__(self, v, x0=0.0, f=1.0):
        self.v, self.x0, self.f = v, x0, f

    def x(self, t):
        return self.x0 + self.v * t

    def reading(self, t):
        return self.f * t / gam(self.v)

    def when(self, n):
        return n * gam(self.v) / self.f


def hit(src, dst, t, speed):
    """Frame time at which a ray leaving src at t with the given frame speed meets dst."""
    return (src.x(t) - speed * t - dst.x0) / (dst.v - speed)


def ratio(src, dst, direction):
    n1, n2 = 2.0, 5.0
    r1 = dst.reading(hit(src, dst, src.when(n1), direction))
    r2 = dst.reading(hit(src, dst, src.when(n2), direction))
    return (r2 - r1) / (n2 - n1)


def radar(obs, t, x):
    side = 1.0 if x >= obs.x(t) else -1.0
    te = (t - side * (x - obs.x0)) / (1 - side * obs.v)
    tr = (t + side * (x - obs.x0)) / (1 + side * obs.v)
    a, b = obs.reading(te), obs.reading(tr)
    return (a + b) / 2, side * (b - a) / 2


print('1. A fixed spacetime with proper-time clocks against the count formulas')
worst = 0.0
N = 2000
for _ in range(N):
    va, vb = sorted(rng.uniform(-0.95, 0.95) for _ in range(2))
    if vb - va < 1e-3:
        vb = va + 1e-3
    a, b = Line(va), Line(vb)
    s = ratio(a, b, 1.0)                      # one count ratio, a behind b
    back = ratio(b, a, -1.0)
    g, gb = (s + 1 / s) / 2, (s - 1 / s) / 2
    vc = rng.uniform(vb + 1e-3, 0.99)
    c = Line(vc)
    relay = ratio(a, c, 1.0) - s * ratio(b, c, 1.0)
    t, x = rng.uniform(-50, 50), rng.uniform(-50, 50)
    ta, xa = radar(a, t, x)
    tb, xb = radar(b, t, x)
    e1 = tb - (g * ta - gb * xa)
    e2 = xb - (g * xa - gb * ta)
    # out and back by proper time
    tt = rng.uniform(5, 40)
    vback = (va - (vb - va) / (1 - va * vb)) / (1 - va * (vb - va) / (1 - va * vb))
    T = (vb * tt - vback * tt) / (va - vback)
    home = T / gam(va)
    trav = tt / gam(vb) + (T - tt) / gam(vback)
    dist = radar(a, tt, b.x(tt))[1]
    e3 = (home - trav) - 2 * dist * (s - 1) / (s + 1)
    scale = max(1.0, abs(ta), abs(xa), abs(tb), abs(xb), home)
    worst = max(worst, abs(back - s) / s, abs(relay) / s, abs(e1) / scale, abs(e2) / scale, abs(e3) / scale)
assert worst < TOL
print(f'{N} random pairs: reverse ratio, relay, radar map and round-trip loss agree with the count formulas, relative error below 1e-9')
print('the fixed spacetime and the exchange rule give the same records in every case tried')

print('2. A free rate function on the same worldlines')
worst = 0.0
for _ in range(N):
    va, vb = sorted(rng.uniform(-0.9, 0.9) for _ in range(2))
    if vb - va < 1e-3:
        vb = va + 1e-3
    fa, fb = rng.uniform(0.5, 2.0), rng.uniform(0.5, 2.0)
    a, b = Line(va, f=fa), Line(vb, f=fb)
    kp, km = ratio(a, b, 1.0), ratio(b, a, -1.0)
    rho, s = math.sqrt(kp / km), math.sqrt(kp * km)
    g, gb = (s + 1 / s) / 2, (s - 1 / s) / 2
    t, x = rng.uniform(-50, 50), rng.uniform(-50, 50)
    ta, xa = radar(a, t, x)
    tb, xb = radar(b, t, x)
    ahead = Line(va, x0=1e4, f=fa)
    two_beam = kp * ratio(ahead, b, -1.0)
    scale = max(1.0, abs(ta), abs(xa), abs(tb), abs(xb))
    worst = max(worst, abs(rho - fb / fa), abs(tb - rho * (g * ta - gb * xa)) / scale,
                abs(xb - rho * (g * xa - gb * ta)) / scale, abs(two_beam - rho * rho))
assert worst < TOL
print(f'{N} random pairs with random clock rates: the scale is the quotient of the two rates, the map is the scale times the symmetric map, and the two-beam product is the scale squared')
v = 0.338
a, b = Line(0.0), Line(v, f=gam(v))
print(f'absolute counters at speed {v}: two-beam excess {ratio(a, b, 1.0) * ratio(Line(0.0, x0=1e4), b, -1.0) - 1:.6f}; formula {v * v / (1 - v * v):.6f}')

print('3. Carriers that keep the motion of their emitter')
worst = 0.0
for _ in range(N):
    b1, b2 = rng.uniform(0.01, 0.45), rng.uniform(0.01, 0.45)
    pa, pb, pc = Line(0.0, f=1.0), Line(b1, f=gam(b1)), Line(b1 + b2, f=gam(b1 + b2))   # absolute counters
    kab = ratio(pa, pb, 1.0 + pa.v)
    kba = ratio(pb, pa, -1.0 + pb.v)
    kbc = ratio(pb, pc, 1.0 + pb.v)
    kac = ratio(pa, pc, 1.0 + pa.v)
    want = -b1 * b2 / ((1 - b1) * (1 - b2) * (1 - b1 - b2))
    worst = max(worst, abs(kab - kba), abs(kab * kbc - kac - want))
assert worst < TOL
print(f'{N} random triples: the two directions agree and relay fails by the stated amount')

print('4. Boosts in three space dimensions')


def boost(vx, vy, vz, K=1.0):
    """Boost of the kinematics with constant K on (t, x, y, z)."""
    v2 = vx * vx + vy * vy + vz * vz
    g = 1.0 / math.sqrt(1.0 - K * v2)
    v = (vx, vy, vz)
    m = [[0.0] * 4 for _ in range(4)]
    m[0][0] = g
    for i in range(3):
        m[0][i + 1] = g * K * v[i]
        m[i + 1][0] = g * v[i]
        for j in range(3):
            m[i + 1][j + 1] = (1.0 if i == j else 0.0) + ((g - 1) * v[i] * v[j] / v2 if v2 else 0.0)
    return m


def mul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def turn(u, w, K=1.0):
    """Boost u then boost w, written as a boost times a rotation. Returns the rotation angle,
    its signed part about z, and how far the remainder is from a pure rotation."""
    lam = mul(boost(*w, K=K), boost(*u, K=K))
    g = lam[0][0]
    vel = [lam[i + 1][0] / g for i in range(3)]              # velocity of the composed motion
    rot = mul(boost(-vel[0], -vel[1], -vel[2], K=K), lam)
    resid = max(abs(rot[0][i]) + abs(rot[i][0]) for i in range(1, 4)) + abs(rot[0][0] - 1)
    ax = [(rot[3][2] - rot[2][3]) / 2, (rot[1][3] - rot[3][1]) / 2, (rot[2][1] - rot[1][2]) / 2]
    sin = math.sqrt(sum(a * a for a in ax))
    cos = (rot[1][1] + rot[2][2] + rot[3][3] - 1) / 2
    return math.atan2(sin, cos), ax[2], resid


worst_resid, worst_perp, worst_small = 0.0, 0.0, 0.0
for _ in range(500):
    u = [rng.uniform(-0.5, 0.5) for _ in range(3)]
    w = [rng.uniform(-0.5, 0.5) for _ in range(3)]
    ang, _, resid = turn(u, w)
    worst_resid = max(worst_resid, resid)
    bu, bw = rng.uniform(0.05, 0.9), rng.uniform(0.05, 0.9)
    ang, _, resid = turn((bu, 0, 0), (0, bw, 0))
    gu, gw = gam(bu), gam(bw)
    worst_perp = max(worst_perp, abs(math.cos(ang) - (gu + gw) / (1 + gu * gw)), resid)
    us = [rng.uniform(-1e-3, 1e-3) for _ in range(3)]
    ws = [rng.uniform(-1e-3, 1e-3) for _ in range(3)]
    cross = math.sqrt((us[1] * ws[2] - us[2] * ws[1]) ** 2 + (us[2] * ws[0] - us[0] * ws[2]) ** 2
                      + (us[0] * ws[1] - us[1] * ws[0]) ** 2)
    ang, _, _ = turn(us, ws)
    worst_small = max(worst_small, abs(ang - cross / 2))
assert worst_resid < 1e-9 and worst_perp < 1e-9 and worst_small < 1e-11, (worst_resid, worst_perp, worst_small)
print('500 random pairs: the product of two boosts is a boost times a rotation; perpendicular boosts turn by the stated cosine; small boosts turn by half the cross product, error below 1e-11 at speeds of 1e-3')
u, w = 2e-3, 3e-3
ref = turn((u, 0, 0), (0, w, 0))[1] / (u * w / 2)
for K in (1.0, 0.25, 0.0, -1.0):
    _, sz, resid = turn((u, 0, 0), (0, w, 0), K=K)
    assert resid < 1e-9
    coeff = sz / (u * w / 2) / ref
    assert abs(coeff - K) < 1e-4, (K, coeff)
    print(f'constant {K:+.2f}: turn over half the product of the speeds = {coeff:+.4f}')
print('the turn carries the same constant as the clock offset, and vanishes with it')

print('5. A gyroscope carried round a circle')


def carried_turn(beta, steps):
    """Carry a spin by Fermi-Walker transport once round a circle. Return the turn of the
    rest-frame spin relative to the fixed axes, over one orbit, in units of 2 pi."""
    g = gam(beta)
    # proper time for one orbit of unit angular rate in frame time: 2 pi / g; orbit radius beta
    def u_a(th):
        ux, uy = -g * beta * math.sin(th), g * beta * math.cos(th)
        # dU/dtau with theta' = g
        ax, ay = -g * g * beta * math.cos(th), -g * g * beta * math.sin(th)
        return (g, ux, uy), (0.0, ax, ay)

    def rhs(th, s):
        u, a = u_a(th)
        dot = -a[0] * s[0] + a[1] * s[1] + a[2] * s[2]
        # dS/dtau = u (a . S); per unit angle divide by g
        return [u[i] * dot / g for i in range(3)]

    def rest_spin(th, s):
        vx, vy = -beta * math.sin(th), beta * math.cos(th)
        b = boost(-vx, -vy, 0.0)
        return [sum(b[i][j] * (s[j] if j < 3 else 0.0) for j in range(3)) for i in range(3)]

    s = [0.0, 1.0, 0.0]                       # spin along x; velocity at theta = 0 is along y
    h = 2 * math.pi / steps
    th = 0.0
    for _ in range(steps):
        k1 = rhs(th, s)
        k2 = rhs(th + h / 2, [s[i] + h / 2 * k1[i] for i in range(3)])
        k3 = rhs(th + h / 2, [s[i] + h / 2 * k2[i] for i in range(3)])
        k4 = rhs(th + h, [s[i] + h * k3[i] for i in range(3)])
        s = [s[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(3)]
        th += h
    r = rest_spin(0.0, s)
    ang = math.atan2(r[2], r[1])
    return -ang / (2 * math.pi), abs(r[0])


for beta in (0.2, 0.548, 0.9):
    g = gam(beta)
    frac, leak = carried_turn(beta, 4000)
    want = (g - 1) % 1.0
    got = frac % 1.0
    assert min(abs(got - want), 1 - abs(got - want)) < 1e-7 and leak < 1e-9
    print(f'speed {beta}: turn per orbit over 2 pi = {got:.6f} modulo 1; rate factor minus one = {g - 1:.6f}')
print('the carried gyroscope lags the orbit by the rate factor minus one per turn, which is the term the readout formula uses')

print('6. A clock on a rod bound by a second carrier')
worst = 0.0
for _ in range(N):
    b = rng.uniform(0.01, 0.9)
    c2 = rng.uniform(max(b + 0.05, 0.5), 3.0)
    L = rng.uniform(0.5, 2.0)
    q = math.sqrt(1 - b * b / (c2 * c2))
    # trace the clock carrier, speed 1, along the moving rod of length L q and across an arm L
    out = L * q / (1 - b)
    ret = L * q / (1 + b)
    across = 2 * L / math.sqrt(1 - b * b)
    want = math.sqrt((1 - b * b / (c2 * c2)) / (1 - b * b))
    worst = max(worst, abs((out + ret) / across - want))
assert worst < TOL
b = 370e3 / 299792458.0
print(f'{N} random cases agree with the two-carrier ratio; at the speed of the Sun through the microwave background, a carrier mismatch d changes the ratio by {b * b:.3e} times d')

print('7. Route against delay')
worst = 0.0
for _ in range(N):
    u, v = rng.uniform(1, 50), rng.uniform(51, 100)
    r, tau = rng.uniform(1.2, 5.0), rng.uniform(0, 20)
    T1, T2, T1b, T2b = u + tau, u / r + tau, v + tau, v / r + tau
    r_hat = (T1b - T1) / (T2b - T2)
    tau_hat = (r_hat * T2 - T1) / (r_hat - 1)
    worst = max(worst, abs(r_hat - r), abs(tau_hat - tau))
assert worst < 1e-8
print(f'{N} random cases: two carriers and two positions return the speed ratio and the common delay, error below 1e-8')
print('all checks passed')
