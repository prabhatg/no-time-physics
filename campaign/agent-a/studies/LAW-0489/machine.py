"""LAW-0489 exact checks. Standard library only. Rational arithmetic throughout."""
from fractions import Fraction as F
from itertools import product, permutations

print('1. Event-by-event exchange in a medium, clocks built from the carrier')
# Medium frame (t, x), carrier speed 1. A probe moves at beta = (e^2-1)/(e^2+1) with rational e.
# A carrier clock is a carrier bouncing across a transverse arm of length 1/2:
# one tick takes gamma units of medium time.


class Probe:
    def __init__(self, e, x0=F(0), t0=F(0), clock='carrier'):
        self.e = F(e)
        self.beta = (self.e ** 2 - 1) / (self.e ** 2 + 1)
        self.gamma = (self.e + 1 / self.e) / 2
        assert self.gamma ** 2 * (1 - self.beta ** 2) == 1
        self.x0, self.t0, self.clock = F(x0), F(t0), clock

    def x(self, t):
        return self.x0 + self.beta * (t - self.t0)

    def count(self, t):
        return t / self.gamma if self.clock == 'carrier' else t

    def time_at(self, n):
        return n * self.gamma if self.clock == 'carrier' else n


def arrive(src, dst, t, rule='wave'):
    """Medium time at which a carrier leaving src at time t reaches dst."""
    right = dst.x(t) > src.x(t) or (dst.x(t) == src.x(t) and dst.beta >= src.beta)
    c = F(1 if right else -1)
    if rule == 'ballistic':
        c += src.beta
    # src.x(t) + c (T - t) = dst.x(T)
    T = (src.x(t) - c * t - dst.x0 + dst.beta * dst.t0) / (dst.beta - c)
    assert T >= t
    return T


def k(src, dst, rule='wave', n1=3, n2=7):
    t1, t2 = src.time_at(F(n1)), src.time_at(F(n2))
    return (dst.count(arrive(src, dst, t2, rule)) - dst.count(arrive(src, dst, t1, rule))) / (n2 - n1)


ES = [F(1, 2), F(1), F(3, 2), F(2), F(3)]
pairs = 0
for ea, eb in product(ES, repeat=2):
    if ea >= eb:
        continue
    a, b = Probe(ea), Probe(eb)
    s = eb / ea
    assert k(a, b) == s and k(b, a) == s
    pairs += 1
print(f'carrier clocks, wave carriers: {pairs} ordered pairs of probes moving through the medium, both count ratios equal e_B/e_A')
triples = 0
for ea, eb, ec in product(ES, repeat=3):
    if not ea < eb < ec:
        continue
    a, b, c = Probe(ea), Probe(eb), Probe(ec)
    assert k(a, c) == k(a, b) * k(b, c)
    # A probe ahead and at rest relative to a: approach is the inverse of recession.
    ahead = Probe(ea, x0=F(1000))
    assert k(b, ahead) == 1 / k(a, b)
    triples += 1
print(f'relay: {triples} triples compose, and approach is the inverse of recession')


def radar(obs, tx, x):
    """Radar coordinates of medium event (tx, x) in obs ticks, by tracing the two carriers."""
    # outgoing carrier leaves obs at te and reaches the event; the echo returns at tr.
    side = 1 if x >= obs.x(tx) else -1
    te = (tx - side * (x - obs.x0) - side * obs.beta * obs.t0) / (1 - side * obs.beta)
    assert te + side * (x - obs.x(te)) == tx
    tr = (tx + side * (x - obs.x0) + side * obs.beta * obs.t0) / (1 + side * obs.beta)
    assert tr - side * (x - obs.x(tr)) == tx
    n1, n2 = obs.count(te), obs.count(tr)
    return (n1 + n2) / 2, side * (n2 - n1) / 2


events = [(F(7), F(2)), (F(11, 3), F(-5, 2)), (F(40), F(9)), (F(3), F(3, 2))]
checked = 0
for ea, eb in product(ES, repeat=2):
    if ea == eb:
        continue
    a, b = Probe(ea), Probe(eb)
    s = eb / ea
    g, gb = (s + 1 / s) / 2, (s - 1 / s) / 2
    for tx, x in events:
        ta, xa = radar(a, tx, x)
        tb, xb = radar(b, tx, x)
        assert tb == g * ta - gb * xa and xb == g * xa - gb * ta
        checked += 1
print(f'radar coordinates from counts: {checked} event and probe-pair cases obey the Lorentz map with gamma = (s + 1/s)/2')
a, b = Probe(F(3, 2)), Probe(F(3))
s = b.e / a.e
g, gb = (s + 1 / s) / 2, (s - 1 / s) / 2
# an event that b assigns time 0 and distance 5: solve from the inverse map
ta, xa = gb * 5, g * 5
print(f'simultaneity offset: b assigns (0, 5), a assigns time {ta} = gamma beta a = {gb * 5}')

print('2. A counter carried out and back, by counting ticks')
rows = 0
for ea, eb in product(ES, repeat=2):
    if ea >= eb:
        continue
    home = Probe(ea)
    out = Probe(eb)
    s = eb / ea
    t_turn = F(24)
    back = Probe(ea * ea / eb, x0=out.x(t_turn), t0=t_turn)
    # reunion: home.x(T) = back.x(T)
    T = (back.x0 - back.beta * back.t0 - home.x0) / (home.beta - back.beta)
    n_home = home.count(T)
    n_trav = out.count(t_turn) + (T - t_turn) / back.gamma
    _, dist = radar(home, t_turn, out.x(t_turn))
    assert n_home - n_trav == 2 * dist * (s - 1) / (s + 1)
    assert n_trav * (s * s + 1) == n_home * 2 * s
    rows += 1
print(f'{rows} round trips at different speeds through the medium: lost ticks = 2 a (s - 1)/(s + 1), ratio 2s/(1 + s^2)')
home, out = Probe(1), Probe(2)
back = Probe(F(1, 2), x0=out.x(F(24)), t0=F(24))
T = (back.x0 - back.beta * back.t0) / (0 - back.beta)
print(f'example s = 2: home counts {home.count(T)}, traveller counts {out.count(F(24)) + (T - 24) / back.gamma}, radar distance {radar(home, F(24), out.x(F(24)))[1]}')

print('3. Counters that are not built from the carrier')
for eb in (F(3, 2), F(2), F(3)):
    a, b = Probe(1, clock='absolute'), Probe(eb, clock='absolute')
    kp, km = k(a, b), k(b, a)
    assert kp == 1 / (1 - b.beta) and km == 1 + b.beta
    assert kp / km == b.gamma ** 2
    ahead = Probe(1, x0=F(1000), clock='absolute')
    product_is = kp * k(ahead, b)
    assert product_is == b.gamma ** 2
    print(f'absolute counters, beta {b.beta}: k+ {kp}, k- {km}, rho^2 = {kp / km}, two-beam product {product_is}, gamma^2 {b.gamma ** 2}')
mix = k(Probe(2, clock='absolute'), Probe(2, x0=F(1)))
print(f'a carrier clock beside an absolute counter in common motion: constant ratio {mix}, no dependence on the pair')

print('4. Carriers that keep the motion of their emitter')
for (b1, b2) in ((F(1, 5), F(1, 4)), (F(1, 10), F(3, 10)), (F(1, 3), F(1, 3))):
    # Galilean composition of medium velocities, absolute counters
    class G:
        def __init__(self, beta, x0=F(0)):
            self.beta, self.x0, self.t0, self.gamma, self.clock = F(beta), F(x0), F(0), F(1), 'absolute'
        x, count, time_at = Probe.x, Probe.count, Probe.time_at
    a, b, c = G(0), G(b1), G(b1 + b2)
    kab, kba, kbc, kac = (k(a, b, 'ballistic'), k(b, a, 'ballistic'), k(b, c, 'ballistic'), k(a, c, 'ballistic'))
    assert kab == kba == 1 / (1 - b1) and kbc == 1 / (1 - b2) and kac == 1 / (1 - b1 - b2)
    defect = kab * kbc - kac
    assert defect == -b1 * b2 / ((1 - b1) * (1 - b2) * (1 - b1 - b2))
    ahead = G(0, x0=F(1000))
    assert k(b, ahead, 'ballistic') * kab == 1 / (1 - b1 ** 2)
    print(f'emission rule, speeds {b1} and {b2}: reciprocal ratios {kab}, relay defect {defect}, approach times recession {1 / (1 - b1 ** 2)}')

print('5. A clock whose rod is bound by a second carrier of speed c2')
for beta, c2 in ((F(3, 5), F(1)), (F(3, 5), F(5, 4)), (F(5, 13), F(13, 12))):
    g2 = 1 / (1 - beta * beta)                       # gamma^2 for the clock carrier, speed 1
    q2 = 1 - beta * beta / (c2 * c2)                 # contraction factor squared for the rod
    # longitudinal tick^2 over transverse tick^2 = q^2 g^2
    ratio2 = q2 * g2
    print(f'beta {beta}, rod carrier speed {c2}: longitudinal over transverse tick, squared = {ratio2}')
    assert (ratio2 == 1) == (c2 == 1)

print('6. One constant for the clock and the gyroscope')
# Affine vector fields on (t, x, y): V(X) = M X + b. Bracket [V, W] = (M_W M_V - M_V M_W) X + M_W b_V - M_V b_W.
def mat(rows):
    return [[F(v) for v in r] for r in rows]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mv(a, v):
    return [sum(a[i][k] * v[k] for k in range(3)) for i in range(3)]


def bracket(v, w):
    (mv_, bv), (mw_, bw) = v, w
    a, b = mm(mw_, mv_), mm(mv_, mw_)
    m = [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]
    p, q = mv(mw_, bv), mv(mv_, bw)
    return (m, [p[i] - q[i] for i in range(3)])


def scale(c, v):
    return ([[c * e for e in r] for r in v[0]], [c * e for e in v[1]])


def add(v, w):
    return ([[v[0][i][j] + w[0][i][j] for j in range(3)] for i in range(3)], [v[1][i] + w[1][i] for i in range(3)])


Z3 = mat([[0, 0, 0]] * 3)
ZERO = (Z3, [F(0)] * 3)


def kinematics(K):
    H = (Z3, [F(1), F(0), F(0)])
    P1 = (Z3, [F(0), F(1), F(0)])
    P2 = (Z3, [F(0), F(0), F(1)])
    J = (mat([[0, 0, 0], [0, 0, -1], [0, 1, 0]]), [F(0)] * 3)
    K1 = (mat([[0, K, 0], [1, 0, 0], [0, 0, 0]]), [F(0)] * 3)
    K2 = (mat([[0, 0, K], [0, 0, 0], [1, 0, 0]]), [F(0)] * 3)
    return H, P1, P2, J, K1, K2


for K in (F(1), F(1, 4), F(0), F(-1)):
    H, P1, P2, J, K1, K2 = kinematics(K)
    assert bracket(K2, P1) == ZERO
    assert bracket(P1, K1) == scale(K, H)
    assert bracket(K1, K2) == scale(K, J)
    assert bracket(K2, H) == scale(-1, P2)
    assert bracket(P1, J) == P2
    gens = [H, P1, P2, J, K1, K2]
    for x, y, z in product(gens, repeat=3):
        assert add(add(bracket(x, bracket(y, z)), bracket(y, bracket(z, x))), bracket(z, bracket(x, y))) == ZERO
print('boost, shift, time shift and rotation fields with constant K = 1, 1/4, 0, -1: the five bracket relations hold and Jacobi holds on all 216 triples')
# The same brackets with independent constants mu (boost-boost) and nu (boost-shift), as structure constants.
NAMES = ['H', 'P1', 'P2', 'J', 'K1', 'K2']


def table(mu, nu):
    t = {}

    def put(a, b, **c):
        t[(a, b)] = c
        t[(b, a)] = {k_: -v for k_, v in c.items()}
    put('J', 'P1', P2=F(-1)); put('J', 'P2', P1=F(1)); put('J', 'K1', K2=F(-1)); put('J', 'K2', K1=F(1))
    put('K1', 'H', P1=F(-1)); put('K2', 'H', P2=F(-1))
    put('K1', 'P1', H=-nu); put('K2', 'P2', H=-nu)
    put('K1', 'K2', J=mu)
    return t


def lie(t, u, v):
    out = {}
    for a, ca in u.items():
        for b, cb in v.items():
            for c, cc in t.get((a, b), {}).items():
                out[c] = out.get(c, 0) + ca * cb * cc
    return {k_: v_ for k_, v_ in out.items() if v_ != 0}


def jacobi_ok(mu, nu):
    t = table(mu, nu)
    for x, y, z in product(NAMES, repeat=3):
        tot = {}
        for p, q, r in ((x, y, z), (y, z, x), (z, x, y)):
            for c, v in lie(t, {p: F(1)}, lie(t, {q: F(1)}, {r: F(1)})).items():
                tot[c] = tot.get(c, 0) + v
        if any(v != 0 for v in tot.values()):
            return False
    return True


grid = [F(i, 4) for i in range(-4, 9)]
good = [(m, n) for m in grid for n in grid if jacobi_ok(m, n)]
assert good == [(m, m) for m in grid]
t = table(F(3), F(2))
res = {}
for p, q, r in (('K1', 'K2', 'P1'), ('K2', 'P1', 'K1'), ('P1', 'K1', 'K2')):
    for c, v in lie(t, {p: F(1)}, lie(t, {q: F(1)}, {r: F(1)})).items():
        res[c] = res.get(c, 0) + v
print(f'independent constants on a {len(grid)} by {len(grid)} grid: Jacobi holds on exactly the {len(good)} diagonal pairs; residue for (K1, K2, P1) at mu 3, nu 2 is {dict(res)} = (mu - nu) P2')

print('7. The turn of a gyroscope carried through two perpendicular boosts')
def boost(bx, by, g):
    # symmetric boost matrix on (t, x, y) with velocity (bx, by), carrier units
    b2 = bx * bx + by * by
    f = (g - 1) / b2 if b2 else F(0)
    return mat([[g, g * bx, g * by], [g * bx, 1 + f * bx * bx, f * bx * by], [g * by, f * bx * by, 1 + f * by * by]])


for eu, ew in ((F(2), F(2)), (F(3, 2), F(3)), (F(11, 10), F(21, 20)), (F(101, 100), F(101, 100))):
    bu, gu = (eu ** 2 - 1) / (eu ** 2 + 1), (eu + 1 / eu) / 2
    bw, gw = (ew ** 2 - 1) / (ew ** 2 + 1), (ew + 1 / ew) / 2
    lam = mm(boost(F(0), bw, gw), boost(bu, F(0), gu))
    cos = (gu + gw) / (1 + gu * gw)
    sin = gu * gw * bu * bw / (1 + gu * gw)
    assert cos * cos + sin * sin == 1
    ok = False
    for sgn in (1, -1):
        rot = mat([[1, 0, 0], [0, cos, -sgn * sin], [0, sgn * sin, cos]])
        rest = mm(rot, lam)
        if all(rest[i][j] == rest[j][i] for i in range(3) for j in range(3)):
            ok = True
    assert ok
    print(f'boosts {bu} then {bw}: turn with sine {sin} = {float(sin):.9f}; one half of the product of the speeds is {float(bu * bw / 2):.9f}; ratio {float(sin / (bu * bw / 2)):.6f}')

print('8. Precession readout with a free gyroscope coefficient')
for name, gam, a in (('electron, 100 keV', F(610999, 510999), F(115965218059, 10 ** 14)), ('muon, magic momentum', F(293, 10), F(116592033, 10 ** 11))):
    for lam_ in (F(1), F(0)):
        meas = (1 + a) - lam_ * (gam - 1) / gam - 1 / gam
        assert meas == a + (1 - lam_) * (gam - 1) / gam
        print(f'{name}: (gamma - 1)/gamma = {float((gam - 1) / gam):.6f}; coefficient {lam_} gives a measured anomaly {float(meas):.9f}')

print('9. Inertia of the energy carried away')
for s in (F(3, 2), F(2), F(3)):
    g = (s + 1 / s) / 2
    eps, M = F(1, 10), F(5)
    seen = eps / 2 * s + eps / 2 / s
    assert seen == g * eps
    # kinetic energy before and after, defined as moving-frame energy minus rest-frame energy
    lost = (g * M - M) - (g * (M - eps) - (M - eps))
    assert lost == (g - 1) * eps
print('two opposite carriers of total energy e are seen with energy gamma e by a probe with count ratio s; kinetic energy falls by (gamma - 1) e, so the central charge falls by e in carrier units')

print('10. Radar, routes and delays')
echo = lambda d, tau: 2 * d + tau
assert echo(F(5), F(0)) == echo(F(3), F(4)) == echo(F(9, 2), F(1))
print('one carrier: distance 5 with no delay, 3 with delay 4 and 9/2 with delay 1 return the same echo count')
u, u2, r, tau = F(12), F(20), F(5, 2), F(3)
T1, T2, T1b, T2b = u + tau, u / r + tau, u2 + tau, u2 / r + tau
assert (T1b - T1) / (T2b - T2) == r and (r * T2 - T1) / (r - 1) == tau
print(f'two carriers, two reflector positions, one common delay: speed ratio {(T1b - T1) / (T2b - T2)} and delay {(r * T2 - T1) / (r - 1)} recovered with no known speed or length')
alt = [(F(12), F(3), F(3)), (F(10), F(5), F(3) + F(12) / r - F(10) / r)]
recs = [(uu + t1, uu / r + t2, uu + 8 + t1, (uu + 8) / r + t2) for uu, t1, t2 in alt]
assert recs[0] == recs[1]
print(f'a delay that scales with each carrier as an extra route would: route 12 with delays 3, 3 and route 10 with delays {alt[1][1]}, {alt[1][2]} give identical records')
print('all checks passed')
