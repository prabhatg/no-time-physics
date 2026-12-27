"""Physical audit for LAW-0488: conservation, energy ledger, causality and the data arithmetic.
Written separately from machine.py, mathcheck.py and score.py. Standard library only."""
import random
from decimal import Decimal as D, getcontext
from math import sqrt

getcontext().prec = 40
rng = random.Random(1036)


def mat(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def mm(x, y):
    n = len(x)
    return [[sum(x[i][k] * y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def bits(i):
    return (i >> 2) & 1, (i >> 1) & 1, i & 1


# Device operators on (a, b, c), index 4a + 2b + c.
A = mat(8, lambda i, j: 1 if bits(j)[:2] == bits(i)[:2] and bits(i)[2] == bits(j)[2] ^ bits(j)[0] else 0)
B = mat(8, lambda i, j: (-1 if bits(j)[1] and bits(j)[2] else 1) if i == j else 0)
ZA = mat(8, lambda i, j: (1 - 2 * bits(j)[0]) if i == j else 0)
ZB = mat(8, lambda i, j: (1 - 2 * bits(j)[1]) if i == j else 0)
S = mat(8, lambda i, j: (-1 if bits(j)[0] and bits(j)[1] else 1) if i == j else 0)
I8 = mat(8, lambda i, j: int(i == j))
assert mm(A, A) == I8 and mm(B, B) == I8
assert mm(B, A) == mm(S, mm(A, B)) and mm(S, A) == mm(A, S) and mm(S, B) == mm(B, S)
for q, name in ((ZA, 'Z_a'), (ZB, 'Z_b')):
    assert mm(q, A) == mm(A, q) and mm(q, B) == mm(B, q) and mm(q, S) == mm(S, q)
print('1. Both interactions conserve the two probe labels. S is a function of those labels.')
# Anything on the carrier doublet that commutes with X and with Z is a multiple of the identity.
X2, Z2 = [[0, 1], [1, 0]], [[1, 0], [0, -1]]
# solve the commutant by brute force over a small integer box
commutant = [(p, q, r, s) for p in range(-2, 3) for q in range(-2, 3) for r in range(-2, 3) for s in range(-2, 3)
             if mm([[p, q], [r, s]], X2) == mm(X2, [[p, q], [r, s]]) and mm([[p, q], [r, s]], Z2) == mm(Z2, [[p, q], [r, s]])]
assert all(q == r == 0 and p == s for p, q, r, s in commutant)
print(f'   carrier doublet: {len(commutant)} integer matrices in the box commute with both gates, all multiples of 1')

print('2. Energy ledger of the one-qubit record, level spacing 1')
H = 1 / sqrt(2)


def run(word):
    v = [1.0, 0.0]
    work_a = work_b = 0.0
    biggest = 0.0
    for e in word:
        before = v[1] ** 2
        v = [v[0], -v[1]] if e == 'A' else [H * (v[0] + v[1]), H * (v[0] - v[1])]
        w = v[1] ** 2 - before
        biggest = max(biggest, abs(w))
        if e == 'A':
            work_a += w
        else:
            work_b += w
    return work_a, work_b, biggest, v[1] ** 2


worst_a = worst_close = 0.0
step_sizes = set()
n_odd = n_even = 0
for n in range(0, 13, 2):
    for k in range(2 ** n):
        word = ''.join('A' if (k >> i) & 1 else 'B' for i in range(n))
        if word.count('A') % 2 or word.count('B') % 2:
            continue
        x = y = m = 0
        for e in word:
            if e == 'A':
                x, m = x ^ 1, m ^ y
            else:
                y ^= 1
        wa, wb, big, final = run(word)
        worst_a = max(worst_a, abs(wa))
        worst_close = max(worst_close, abs(wb - m))
        step_sizes.add(round(big, 9))
        n_odd += m
        n_even += 1 - m
print(f'   closed words through length 12: {n_odd} odd, {n_even} even')
assert worst_a == 0.0 and worst_close < 1e-12
print('   work by A events exactly zero; work by B events equals the order bit within 1e-12')
print(f'   largest single-event exchange over all words: {sorted(step_sizes)}')

print('3. Nothing local to the carrier or the probes separately beats the stated ceilings')


def rand_vec(n):
    v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
    s = sqrt(sum(abs(x) ** 2 for x in v))
    return [x / s for x in v]


worst = 0.0
for _ in range(2000):
    # probes entangled with a two-level spectator, carrier in |0>; index 4a + 2b + sp
    psi = rand_vec(8)
    odd = [(-x if (i >> 2) & 1 and (i >> 1) & 1 else x) for i, x in enumerate(psi)]
    # reduced state of spectator alone and of (b, spectator)
    def red(v, keep):
        out = {}
        for i, x in enumerate(v):
            for j, y in enumerate(v):
                ki = tuple((i >> s) & 1 for s in keep)
                kj = tuple((j >> s) & 1 for s in keep)
                ri = tuple((i >> s) & 1 for s in (2, 1, 0) if s not in keep)
                rj = tuple((j >> s) & 1 for s in (2, 1, 0) if s not in keep)
                if ri == rj:
                    out[(ki, kj)] = out.get((ki, kj), 0) + x * y.conjugate()
        return out
    r0, r1 = red(psi, (0,)), red(odd, (0,))
    worst = max(worst, max(abs(r0[k] - r1[k]) for k in r0))
assert worst < 1e-12
print('   spectator entangled with the probes: its state changes by less than 1e-12 between odd and even')
worst = 0.0
for _ in range(2000):
    diag = [rng.random() for _ in range(4)]
    tot = sum(diag)
    v3 = rand_vec(3)
    w = rng.random()
    # block-diagonal probe state: a pure state on {00, 01, 10} mixed with |11>
    rho = [[(1 - w) * v3[i] * v3[j].conjugate() if i < 3 and j < 3 else (w if i == j == 3 else 0) for j in range(4)] for i in range(4)]
    e = [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(4)] for _ in range(4)]
    e = [[e[i][j] + e[j][i].conjugate() for j in range(4)] for i in range(4)]
    gap = sum((e[i][j] * rho[j][i] * ((-1 if i == 3 else 1) * (-1 if j == 3 else 1) - 1)).real for i in range(4) for j in range(4))
    worst = max(worst, abs(gap))
assert worst < 1e-12
print('   no coherence between the 11 branch and the rest (a superselected label): gap below 1e-12 for any observable')
worst = 0.0
for _ in range(2000):
    v = rand_vec(4)
    e = [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(4)] for _ in range(4)]
    e = [[e[i][j] + e[j][i].conjugate() for j in range(4)] for i in range(4)]
    sym = [[e[i][j] * (1 if (i == 3) == (j == 3) else 0) for j in range(4)] for i in range(4)]
    sv = v[:3] + [-v[3]]
    f = lambda u: sum(u[i].conjugate() * sym[i][j] * u[j] for i in range(4) for j in range(4)).real
    worst = max(worst, abs(f(sv) - f(v)))
assert worst < 1e-12
print('   instrument that respects the label (commutes with S): gap below 1e-12 for any state')

print('4. Mark model against direct simulation')
for mu in (0.0, 0.25, 1.0):
    # balanced phase gate: branches 01 and 10 close a loop. A mark multiplies their coherence with 00, 11 by 1 - mu.
    amp = [0.5, 0.5j, 0.5j, 0.5]
    loop = [0, 1, 1, 0]
    fid = sum((amp[i].conjugate() * amp[i] * amp[j].conjugate() * amp[j]).real * (1 if loop[i] == loop[j] else 1 - mu)
              for i in range(4) for j in range(4))
    r = (2 - 2 * (1 - mu)) / (2 + 2 * (1 - mu))
    print(f'   mu {mu}: gate fidelity {fid:.4f} (formula {1 - mu / 2:.4f}); two-point dark over bright {r:.4f} (formula {mu / (2 - mu):.4f})')
    assert abs(fid - (1 - mu / 2)) < 1e-12 and abs(r - mu / (2 - mu)) < 1e-12

print('5. Data arithmetic repeated in 40-digit decimals')
x, s = D('0.0025'), D('0.0007')
print(f'   ion gate: mu 95% limit {2 * (x + D("1.645") * s)}; distance of F = 0.5 in standard errors {(D("0.5") - x) / s:.1f}')
x2 = D('0.0011')
print(f'   ion gate, isolated error: mu 95% limit {2 * (x2 + D("1.645") * s)}')
pi = D('3.141592653589793238462643383279502884197')
t1 = D('31.5e-6')
gmax = D('8e6')
r1 = (1 / (2 * pi * t1)) / gmax
r2 = D('0.03e6') / gmax
print(f'   giant atom: ratios {r1:.4e} and {r2:.4e}; mu bounds {2 * r1 / (1 + r1):.4e} and {2 * r2 / (1 + r2):.4e}')
beta = D('0.338')
y = (1 - beta * beta).sqrt()
coef = y / (2 * (1 - y))
eps, seps = D('1.5e-9'), D('2.3e-9')
print(f'   moving ion: 1/gamma {y:.9f}, coefficient {coef:.6f}, kappa - 1 = {-coef * eps:.3e} +- {coef * seps:.3e}')
c = D(299792458)
nu = D('429228004229873')
print(f'   strontium half period: a v = {c * c / (2 * nu):.4f} m^2/s')
print('audit complete')
