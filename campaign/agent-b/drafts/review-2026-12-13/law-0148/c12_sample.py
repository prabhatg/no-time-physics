"""Agent B: test Agent A's rank-seven boundary sample (#332, charts/README.md) through order five
with a different route from A's polarized C++ tensors and sample.cpp.
Tangent: x=y=r=1, v=3, other five free inputs 0:
  a = a12 + a16 + 3 a18 + 4 a20 + 3 a21 + a24
Second coefficient from A's printed formulas: b7 = -8, b8 = -40/3, b9 = -2, b23 = 4.
Orders 2..5 are built by full products. A nonzero class at order n is accepted only if it lies in
the image of J(a) = Dp(a); it is then repaired by a closed addition at order n-2 (solved on J's pivot
minor), and the build restarts. A class outside the image is a cokernel obstruction and is reported.
Also: p(a) = 0 from the cubic table, and first-order charged ranks with A's mixed.charged."""
import time
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, compute, char
from physics.fterms import dual_vector
import sympy as sp
t0 = time.time()
base = Base('0111'); a = base.A
tan = {12: 1, 16: 1, 18: 3, 20: 4, 21: 3, 24: 1}
bv = {7: F(-8), 8: F(-40, 3), 9: F(-2), 23: F(4)}
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = sp.Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
xs = sp.symbols('s0:26'); pc = sp.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i_, j_, k_, l_, c_ = map(sp.Rational, line.split()); pc[i_] += c_ * xs[j_] * xs[k_] * xs[l_]
sub = {u: tan.get(n, 0) for n, u in enumerate(xs)}
print('p(a) =', list(pc.subs(sub)))
J = pc.jacobian(xs).subs(sub); print('J symmetric', J == J.T, 'rank', J.rank())
Kn = J.nullspace(); print('kernel dim', len(Kn))
piv = J.rref()[1]; Jpp = J.extract(list(piv), list(piv))
def vec2coch(v):
    idx = [i for i in range(26) if v[i]]
    return combine([a[i] for i in idx], [v[i] for i in idx]) if idx else {}
def rows_of(src): return (base.coord(src).T * P).T
extra = {2: vec2coch([bv.get(i, 0) for i in range(26)])}
for attempt in range(4):
    A = [None, combine([a[i] for i in tan], list(tan.values()))]; bad = None
    for n in range(2, 6):
        R = {}
        for i in range(1, n): add(R, mul(A[i], A[n - i]))
        r = rows_of(R)
        if any(r):
            proj = [sum(k[i] * r[i] for i in range(26)) for k in Kn]
            print('order', n, 'class rows', [(j, str(r[j])) for j in range(26) if r[j]], '| cokernel projection', [str(v) for v in proj], flush=True)
            if any(proj):
                print('COKERNEL OBSTRUCTION at order', n); raise SystemExit
            s = Jpp.LUsolve(sp.Matrix([r[i] for i in piv])); d = [0] * 26
            for k_, i_ in enumerate(piv): d[i_] = F(int(sp.fraction(s[k_])[0]), int(sp.fraction(s[k_])[1]))
            assert J * sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in d]) == r
            extra.setdefault(n - 2, {}); add(extra[n - 2], vec2coch(d)); bad = n; break
        z = base.solve({k: -v for k, v in R.items()})
        if n in extra: add(z, extra[n])
        A.append(z); print('order', n, 'exact, primitive terms', len(z), round(time.time() - t0), 's', flush=True)
    if bad is None: break
    print('repaired order', bad, 'at order', bad - 2, flush=True)
R6 = {}
for i in range(1, 6): add(R6, mul(A[i], A[6 - i]))
r = rows_of(R6); proj = [sum(k[i] * r[i] for i in range(26)) for k in Kn]
print('order 6 class rows', [(j, str(r[j])) for j in range(26) if r[j]])
print('order 6 cokernel projection (with these particular c, d; kernel parts of c and d4 are still free):', [str(v) for v in proj])
print('done', round(time.time() - t0), 's', flush=True)
