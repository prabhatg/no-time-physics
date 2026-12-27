"""Second evaluator for LAW-0488. Written separately from machine.py.
Complex state vectors, random instruments and Bloch rotations. Standard library only."""
import cmath
import random
from math import sqrt, exp, pi, sin, cos

rng = random.Random(488)


# ---------- the device as a state-vector simulation, index = 4a + 2b + c ----------
def gate_a(psi):
    out = psi[:]
    for b in range(2):
        out[4 + 2 * b], out[4 + 2 * b + 1] = psi[4 + 2 * b + 1], psi[4 + 2 * b]
    return out


def gate_b(psi):
    out = psi[:]
    for a in range(2):
        out[4 * a + 3] = -psi[4 * a + 3]
    return out


def rand_state(n):
    v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
    s = sqrt(sum(abs(x) ** 2 for x in v))
    return [x / s for x in v]


def bloch_turn(axis, vec):
    """Half turn of a Bloch vector about a unit axis: v -> 2 (n.v) n - v."""
    d = sum(n * x for n, x in zip(axis, vec))
    return [2 * d * n - x for n, x in zip(axis, vec)]


AX_A = [0.0, 0.0, 1.0]
AX_B = [1 / sqrt(2), 0.0, 1 / sqrt(2)]
tested = fail = longest = 0
bloch_fail = 0
for _ in range(4000):
    probes = rand_state(4)
    psi = [0j] * 8
    for i in range(4):
        psi[2 * i] = probes[i]
    start = psi[:]
    s = (0, 0, 0)
    bloch = [0.0, 0.0, 1.0]
    n = 0
    while n < 80:
        if rng.random() < 0.5:
            psi, s, bloch = gate_a(psi), (s[0] ^ 1, s[1], s[2] ^ s[1]), bloch_turn(AX_A, bloch)
        else:
            psi, s, bloch = gate_b(psi), (s[0], s[1] ^ 1, s[2]), bloch_turn(AX_B, bloch)
        n += 1
        if s == (0, 0, 0) and abs(bloch[2] - 1) > 1e-9:
            bloch_fail += 1
        if s == (0, 0, 1):
            break
    if s != (0, 0, 1):
        continue
    tested += 1
    longest = max(longest, n)
    want = start[:]
    want[6] = -want[6]
    err = max(abs(x - y) for x, y in zip(psi, want))
    leak = max(abs(psi[2 * i + 1]) for i in range(4))
    if err > 1e-9 or leak > 1e-12:
        fail += 1
    if abs(bloch[2] + 1) > 1e-9:
        bloch_fail += 1
print(f'random first-passage histories accepted {tested}, longest {longest}, gate or carrier failures {fail}')
print(f'Bloch-vector record: wrong readings at idle or at acceptance {bloch_fail}')

# ---------- commuting quantum meters ----------
w3 = cmath.exp(2j * pi / 3)
UA = [1, w3, w3 * w3]
UB = [1, w3 * w3, w3]
worst = 0.0
classes = {}
for n in range(9):
    for k in range(2 ** n):
        word = [(k >> i) & 1 for i in range(n)]
        m = [1 / sqrt(3)] * 3
        for e in word:
            m = [u * x for u, x in zip(UA if e else UB, m)]
        key = (sum(word), n - sum(word))
        if key in classes:
            worst = max(worst, max(abs(x - y) for x, y in zip(m, classes[key])))
        else:
            classes[key] = m
assert worst < 1e-12
print('commuting three-level meter, words through length 8: spread within every count class below 1e-12')


# ---------- random instruments against the ceiling ----------
def unitary(n):
    cols = []
    for _ in range(n):
        v = rand_state(n)
        for u in cols:
            d = sum(a.conjugate() * b for a, b in zip(u, v))
            v = [b - d * a for a, b in zip(u, v)]
        s = sqrt(sum(abs(x) ** 2 for x in v))
        cols.append([x / s for x in v])
    return cols


def effect(n):
    u = unitary(n)
    lam = [rng.random() for _ in range(n)]
    return [[sum(lam[k] * u[k][i] * u[k][j].conjugate() for k in range(n)) for j in range(n)] for i in range(n)]


def expect(e, v):
    return sum(v[i].conjugate() * e[i][j] * v[j] for i in range(len(v)) for j in range(len(v))).real


ratio = 0.0
for _ in range(20000):
    v = rand_state(4)
    p = abs(v[3]) ** 2
    sv = v[:3] + [-v[3]]
    e = effect(4)
    gap = expect(e, sv) - expect(e, v)
    ratio = max(ratio, abs(gap) / (2 * sqrt(p * (1 - p))))
print(f'20000 random pure probe states and effects: largest gap over the ceiling {ratio:.6f}')
attained = 0.0
for _ in range(200):
    v = rand_state(4)
    p = abs(v[3]) ** 2
    plus = v[:3] + [0j]
    minus = [0j] * 3 + [v[3]]
    a = [x / sqrt(1 - p) for x in plus]
    b = [x / sqrt(p) for x in minus]
    opt = [(x - y) / sqrt(2) for x, y in zip(a, b)]
    proj = [[opt[i] * opt[j].conjugate() for j in range(4)] for i in range(4)]
    sv = v[:3] + [-v[3]]
    attained = max(attained, abs(expect(proj, sv) - expect(proj, v) - 2 * sqrt(p * (1 - p))))
assert attained < 1e-12
print('optimal projector: reaches the ceiling within 1e-12 on 200 states')
ratio = 0.0
for _ in range(5000):
    mix = [rand_state(4) for _ in range(3)]
    wts = [rng.random() for _ in range(3)]
    tot = sum(wts)
    rho = [[sum(w / tot * v[i] * v[j].conjugate() for w, v in zip(wts, mix)) for j in range(4)] for i in range(4)]
    block = 2 * sqrt(sum(abs(rho[i][3]) ** 2 for i in range(3)))
    e = effect(4)
    gap = 0.0
    for i in range(4):
        for j in range(4):
            sign = (-1 if i == 3 else 1) * (-1 if j == 3 else 1)
            gap += (e[i][j] * rho[j][i] * (sign - 1)).real
    ratio = max(ratio, abs(gap) / block)
print(f'5000 random mixed probe states: largest gap over twice the block norm {ratio:.6f}')
ratio = 0.0
for _ in range(5000):
    va, vb = rand_state(2), rand_state(2)
    q1 = abs(vb[1]) ** 2
    coh = abs(va[0] * va[1].conjugate())
    e = effect(2)
    even = expect(e, va)
    za = [va[0], -va[1]]
    odd = (1 - q1) * even + q1 * expect(e, za)
    ratio = max(ratio, abs(odd - even) / (q1 * 2 * coh))
print(f'5000 single-probe instruments: largest gap over q1 times twice the coherence {ratio:.6f}')

# ---------- a record that radiates between events ----------
H = 1 / sqrt(2)


def radiate(word, gt):
    """Real density matrix of the one-qubit record. Decay for time tau after every event except the last."""
    r = [[1.0, 0.0], [0.0, 0.0]]
    out = 0.0
    for k, e in enumerate(word):
        if e == 'A':
            r = [[r[0][0], -r[0][1]], [-r[1][0], r[1][1]]]
        else:
            a, b, c, d = r[0][0], r[0][1], r[1][0], r[1][1]
            r = [[H * H * (a + b + c + d), H * H * (a - b + c - d)], [H * H * (a + b - c - d), H * H * (a - b - c + d)]]
        if k < len(word) - 1:
            lost = r[1][1] * (1 - exp(-gt))
            out += lost
            damp = exp(-gt / 2)
            r = [[r[0][0] + lost, r[0][1] * damp], [r[1][0] * damp, r[1][1] - lost]]
    return out, r[1][1]


exposure = {'AABB': 0.5, 'ABBA': 0.5, 'BBAA': 0.5, 'BAAB': 1.5, 'ABAB': 1.0, 'BABA': 2.0}
for gt in (0.001, 0.01, 0.1):
    row = []
    for w in ('AABB', 'ABBA', 'BBAA', 'BAAB', 'ABAB', 'BABA'):
        early, final = radiate(w, gt)
        row.append(f'{w} {early:.6f}/{final:.6f}')
        assert abs(early - gt * exposure[w]) < 3 * gt * gt
        if final < 0.5:
            assert abs(early + final - gt * (exposure[w] + (0.75 if w == 'BAAB' else 0.25))) < 5 * gt * gt
    print(f'rate times dwell {gt}: emitted before the end / excited at the end: ' + '  '.join(row))
print('first order in rate times dwell, even words: before the end 1/2, 1/2, 1/2, 3/2; left excited 1/4, 1/4, 1/4, 3/4; mean total 9/8')

# ---------- boost and translation ----------
c = 299792458.0
worst_t = worst_x = 0.0
for _ in range(2000):
    beta = rng.uniform(-0.9, 0.9)
    v = beta * c
    g = 1 / sqrt(1 - beta * beta)
    a = rng.uniform(-1e3, 1e3)
    t, x = rng.uniform(-1e-5, 1e-5), rng.uniform(-1e3, 1e3)
    t1, x1 = t, x + a
    t2, x2 = g * (t1 - v * x1 / c ** 2), g * (x1 - v * t1)
    t3, x3 = t2, x2 - a
    t4, x4 = g * (t3 + v * x3 / c ** 2), g * (x3 + v * t3)
    worst_t = max(worst_t, abs((t4 - t) + g * a * v / c ** 2) / (abs(g * a * v / c ** 2) + 1e-30))
    worst_x = max(worst_x, abs((x4 - x) + (g - 1) * a) / (abs(a) + 1e-30))
assert worst_t < 1e-9 and worst_x < 1e-9
print('2000 random loops: relative miss in the time shift and in the space shift below 1e-9')
nu_sr = 429228004229873.0
print(f'half-period clock offset for the strontium optical clock needs a v = c^2/(2 nu) = {c * c / (2 * nu_sr):.3f} m^2/s')
print(f'that offset is {1 / (2 * nu_sr):.4e} s; ten metres at ten metres per second gives {10 * 10 / c ** 2:.4e} s')
