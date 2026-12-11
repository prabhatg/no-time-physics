#!/usr/bin/env python3
"""Agent B · independent probe of T618 (LAW-0055).  No count.  Standard library only; exact rationals except where matrices
are multiplied (complex doubles, tolerance 1e-12).  Usage: python3 order_probe.py > output.txt
Nothing here imports or reads Agent A's code or tables.  The algebra is rebuilt from the protocol's words:
X advances a d-state label by one, Z multiplies the branch by exp(2 pi i s / d)."""
import cmath, itertools, math
from fractions import Fraction as F

def words(nx, nz):
    for pos in itertools.combinations(range(nx + nz), nx):
        yield "".join("X" if i in pos else "Z" for i in range(nx + nz))

def inversions(w):          # X-before-Z pairs
    x = t = 0
    for c in w:
        if c == "X": x += 1
        else: t += x
    return t

def area(w):                # lattice path: X one step right, Z one step up; unit cells between the path and the corner path "all Z first"
    up = a = 0; height = w.count("Z")
    for c in w:
        if c == "X": a += height - up
        else: up += 1
    return a

def phase_by_matrices(w, d):  # product applied to label 0; returns k with product = omega^k * identity, or None
    om = cmath.exp(2j * math.pi / d); s, amp = 0, 1 + 0j
    for c in w:               # leftmost letter acts first
        if c == "X": s = (s + 1) % d
        else: amp *= om ** s
    if s != 0: return None
    ks = [k for k in range(d) if abs(amp - om ** k) < 1e-12]
    return ks[0] if len(ks) == 1 else None

def law(d, nx=None, nz=None):
    nx = d if nx is None else nx; nz = d if nz is None else nz; out = {}
    for w in words(nx, nz):
        k = inversions(w) % d
        assert k == phase_by_matrices(w, d) and inversions(w) == area(w)
        out[k] = out.get(k, 0) + 1
    return out

def circ(a, b):             # shorter arc between two phases in turns
    x = abs(a - b) % 1; return min(x, 1 - x)

print("1. order phase rebuilt from the protocol's words; inversion count = area under the lattice path = matrix product")
LA, LB = law(2), law(3); nA, nB = sum(LA.values()), sum(LB.values())
print("   A (d=2):", sorted(LA.items()), "of", nA, "  B (d=3):", sorted(LB.items()), "of", nB)
print("   calibration words: XZXZ ->", F(inversions("XZXZ") % 2, 2), " XZXXZZ ->", F(inversions("XZXXZZ") % 3, 3), " zero controls:", inversions("XXZZ") % 2, inversions("XXXZZZ") % 3)

print("2. the ceiling as a transport problem with uniform word marginals (120 = 6 x 20 unit masses)")
pA = {F(k, 2): F(v, nA) for k, v in LA.items()}; pB = {F(k, 3): F(v, nB) for k, v in LB.items()}
prod = sum(pA[a] * pB[b] for a in pA for b in pB if a == b)
print("   independent pairing, fixed zero: %s = %d of 120" % (prod, prod * 120))
best = {}
for off in range(6):         # any common phase origin, in sixths of a turn
    o = F(off, 6); best[off] = sum(min(pA[a], pB[b]) for a in pA for b in pB if (b - a - o) % 1 == 0)
print("   best coupling by origin offset (sixths):", {k: int(v * 120) for k, v in best.items()}, "-> ceiling", int(max(best.values()) * 120), "of 120 = 1 - total variation distance of the two phase laws")
# brute force over every integer table with the class margins, to confirm the closed form
MA = {a: int(pA[a] * 120) for a in pA}; MB = {b: int(pB[b] * 120) for b in pB}; a0, a1 = sorted(MA); b0, b1, b2 = sorted(MB)
top = 0; cost1 = cost2 = None
for x0 in range(0, min(MA[a0], MB[b0]) + 1):
    for x1 in range(0, min(MA[a0] - x0, MB[b1]) + 1):
        x2 = MA[a0] - x0 - x1
        if x2 > MB[b2]: continue
        y = (MB[b0] - x0, MB[b1] - x1, MB[b2] - x2)
        if min(y) < 0 or sum(y) != MA[a1]: continue
        T = {(a0, b0): x0, (a0, b1): x1, (a0, b2): x2, (a1, b0): y[0], (a1, b1): y[1], (a1, b2): y[2]}
        top = max(top, sum(v for (a, b), v in T.items() if circ(a, b) <= F(1, 100)))
        c1 = sum(v * circ(a, b) for (a, b), v in T.items()) / 120; c2 = sum(v * circ(a, b) ** 2 for (a, b), v in T.items()) / 120
        cost1 = c1 if cost1 is None else min(cost1, c1); cost2 = c2 if cost2 is None else min(cost2, c2)
print("   brute force over all integer couplings: most matches within 0.01 turn =", top, "of 120")
print("   with no threshold at all: least mean arc distance = %s turn (%.4f); least mean square = %s turn^2 (rms %.4f turn)" % (cost1, cost1, cost2, math.sqrt(cost2)))
ind2 = sum(pA[a] * pB[b] * circ(a, b) ** 2 for a in pA for b in pB)
print("   independent pairing: mean square arc distance = %s turn^2" % ind2)
print("   if word frequencies are free instead of uniform the ceiling is 120 of 120 (choose zero-phase words only): the bound is a statement about the marginals")

print("3. what free ordering does as the inventory grows (same d at both ends of the queue)")
for d in range(2, 9):
    L = law(d); n = sum(L.values()); mx = max(L.values()); tv = sum(abs(F(v, n) - F(1, d)) for v in L.values()) / 2
    print("   d=%d  words=%5d  largest phase class=%.4f  distance from the uniform law=%.4f  inversions: mean %s, variance %s" % (d, n, mx / n, tv, F(d * d, 2), F(d * d * (2 * d + 1), 12)))
print("   ceilings for other unlike pairs (1 - total variation, best origin among multiples of 1/lcm):")
for d1, d2 in ((2, 3), (2, 4), (3, 4), (3, 5), (4, 6), (5, 7)):
    L1, L2 = law(d1), law(d2); n1, n2 = sum(L1.values()), sum(L2.values()); l = d1 * d2 // math.gcd(d1, d2); b = 0
    for off in range(l):
        b = max(b, sum(min(F(v1, n1), F(v2, n2)) for k1, v1 in L1.items() for k2, v2 in L2.items() if (F(k2, d2) - F(k1, d1) - F(off, l)) % 1 == 0))
    print("     d=(%d,%d): fixed zero, independent %.4f; ceiling under any coupling %.4f" % (d1, d2, sum(F(L1.get(0, 0), n1) * F(L2.get(0, 0), n2) for _ in [0]), b))

print("4. a local interlock (one private latch: X enabled when the latch is clear and sets it, Z enabled when set and clears it)")
for d in (2, 3, 4, 5):
    reach = []
    def go(w, latch, nx, nz):
        if nx == 0 and nz == 0: reach.append(w); return
        if latch == 0 and nx: go(w + "X", 1, nx - 1, nz)
        if latch == 1 and nz: go(w + "Z", 0, nx, nz - 1)
    go("", 0, d, d)
    print("   d=%d  reachable words: %s  phase %s turn  (all words: %d)" % (d, reach, F(inversions(reach[0]) % d, d), math.comb(2 * d, d)))
print("   one history per inventory: nothing is left to pair freely; the reading per cycle is d(d+1)/2 mod d, i.e. 1/2 turn for even d and 0 for odd d")

print("5. a mark that commutes with the shift (dispersive): the mark multiplies the occupied branch by exp(2 pi i theta), whatever the label")
def disp_phase(w, theta): return (w.count("Z") * theta) % 1
thA, thB = F(3, 10), F(1, 5)       # one calibration: 2 thA = 3 thB mod 1
assert (2 * thA - 3 * thB) % 1 == 0
SA = {disp_phase(w, thA) for w in words(2, 2)}; SB = {disp_phase(w, thB) for w in words(3, 3)}
print("   A words give", [str(v) for v in sorted(SA)], " B words give", [str(v) for v in sorted(SB)], "-> matches among the 120 pairs:", sum(1 for a in words(2, 2) for b in words(3, 3) if circ(disp_phase(a, thA), disp_phase(b, thB)) <= F(1, 100)))
held = [(k, (2 * k * thA) % 1, (3 * k * thB) % 1) for k in (2, 3, 5, 7)]
print("   held-out inventories (2k marks at A, 3k at B), same calibration:", [(k, str(a), str(b), a == b) for k, a, b in held])
print("   the phase is not constant (%s per mark at A) and every ordering agrees: counts alone, hence the energy record alone, predict it" % thA)

print("6. a mark that reads an invariant of the shift (symmetry): two labels advanced together, the mark reads their difference")
def sym_phase(w, d, delta):
    om = cmath.exp(2j * math.pi / d); s, t, amp = 0, delta % d, 1 + 0j
    for c in w:
        if c == "X": s, t = (s + 1) % d, (t + 1) % d
        else: amp *= om ** ((t - s) % d)
    assert s == 0
    return round((cmath.phase(amp) / (2 * math.pi)) % 1 * d) % d
for d, nz, delta in ((2, 1, 1), (3, 1, 1), (3, 2, 1), (3, 3, 1)):
    S = {sym_phase(w, d, delta) for w in words(d, nz)}
    print("   d=%d, %d marks, prepared difference %d: phases over all %d orderings = %s (in units of 1/%d turn)" % (d, nz, delta, math.comb(d + nz, nz), sorted(S), d))
print("   order-free and not constant: the phase is (number of marks) x (prepared difference) / d; with d marks it is a whole turn, so the inventory must differ from T618's to show it")
