"""Agent B: order-five cokernel conditions for symmetry-breaking b2 at 0111, a = a16 + 3 a21 + a24.
Linearize the Maurer-Cartan arc t a + t^2 (A2 + e b) + t^3 (A3 + e B3) + ... about Agent A's
symmetric jet A1..A5 (mixed.jet). For a cocycle b:
  d B3 = -(a b + b a)                         (class 0 by quadratic flatness; checked)
  d B4 = -(a B3 + B3 a + A2 b + b A2)          (class = J b; must vanish for b in ker J; checked)
  S5   = -(a B4 + B4 a + A2 B3 + B3 A2 + A3 b + b A3)
The class of S5, paired with the 26 dual tests and projected on coker J, is l.Dp4(a)[b] (the cubic
part (1/2) D2p3(a)[b,b] is second order in e and was shown to vanish on coker J in c4).
Order five can be solved iff that projection vanishes. b ranges over all of ker J, character by character (extends c6 from 10 to 15 directions; was: the four characters
(0,0,1,2), (1,1,1,0), (2,2,0,2), (2,2,2,0) under G0 found in c5."""
import time, sys
from itertools import product
import sympy as s
from mixed import jet, wt
from variation import Base, combine
from obstruction import mul, add, compute, char
from physics.fterms import dual_vector

t0 = time.time()
base = Base('0111')
A = jet(base, 5)
print('jet', round(time.time() - t0), 's', flush=True)
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = s.Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
assert P.rank() == 26
def dualrow(w):
    return (base.coord(w).T * P).T
# characters under G0
H = [next(iter(set(map(wt, w)))) for w in base.A]
G0 = [g for g in product(range(3), repeat=5) if sum((a - b) * c for a, b, c in zip(H[16], H[24], g)) % 3 == 0]
basis = []
def span(B):
    S = {(0,)*5}
    for b in B: S = {tuple((x + k*y) % 3 for x, y in zip(q, b)) for q in S for k in range(3)}
    return S
for g in G0:
    if g not in span(basis): basis.append(g)
ch = lambda w: tuple(sum(a*b for a, b in zip(w, g)) % 3 for g in basis)
C = [ch(w) for w in H]
x = s.symbols('s0:26'); p = s.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i, j, k, l, c = map(s.Rational, line.split()); p[i] += c * x[j] * x[k] * x[l]
J = p.jacobian(x).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(x)})
Lnull = J.T.nullspace()
h = s.zeros(26, 1); h[7] = s.Rational(5, 2); h[17] = 1
targets = sorted(set(C))
dirs = []
for c in targets:
    idx = [i for i in range(26) if C[i] == c]
    sub = J[:, idx]
    for v in sub.nullspace():
        full = s.zeros(26, 1)
        for k, i in enumerate(idx): full[i] = v[k]
        dirs.append((c, full))
print('directions', len(dirs), [(c, [(i, str(v[i])) for i in range(26) if v[i]]) for c, v in dirs], flush=True)
a, A2, A3 = A[1], A[2], A[3]
cols = []
for n_, (c, vec) in enumerate(dirs):
    b = combine(base.A, vec)
    w = mul(a, b); add(w, mul(b, a))
    assert not any(base.coord(w)), 'order-3 class nonzero'
    B3 = base.solve({u: -v for u, v in w.items()})
    w = mul(a, B3); add(w, mul(B3, a)); add(w, mul(A2, b)); add(w, mul(b, A2))
    r4 = dualrow(w)
    assert not any(r4), ('order-4 class nonzero', r4.T)
    B4 = base.solve({u: -v for u, v in w.items()})
    w = mul(a, B4); add(w, mul(B4, a)); add(w, mul(A2, B3)); add(w, mul(B3, A2)); add(w, mul(A3, b)); add(w, mul(b, A3))
    r5 = dualrow(w)
    proj = [ (l.T * r5)[0] for l in Lnull ]
    cols.append(proj)
    print('dir', n_, c, 'order-5 dual row', [(i, str(v)) for i, v in enumerate(r5) if v],
          '| coker projection nonzero entries', sum(1 for q in proj if q), '| h.r5', h.dot(r5), round(time.time() - t0), 's', flush=True)
M5 = s.Matrix(cols).T
print('order-5 cokernel matrix', M5.shape, 'rank', M5.rank())
for c in targets:
    ids = [k for k, (cc, _) in enumerate(dirs) if cc == c]
    print('character', c, 'directions', ids, 'rank on these', M5[:, ids].rank() if ids else 0)
Y = M5.nullspace()
print('allowed b2 space (order-5 solvable) dimension', len(Y))
for y in Y: print('  allowed combo', [(k, str(y[k])) for k in range(len(y)) if y[k]])
print('done', round(time.time() - t0), 's')
