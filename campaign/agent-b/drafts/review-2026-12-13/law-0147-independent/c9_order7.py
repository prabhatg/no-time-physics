"""Agent B: independent order-seven check of the repaired 0111 jet (Agent A's PR #325 claims
<a, R7> = -162 theta^2). Coefficients live in Q(theta), theta^3 = 2, stored as three rational
cochains (components on 1, theta, theta^2). The shared product and primitive solver are Q-linear,
so each component is solved separately, and a class vanishes iff all three component classes vanish.
Route: full cochain products at every order (no residue masks), the degree-six source is solved
exactly (asserting its class is zero), and the full degree-seven product is materialized one
theta-component at a time, checked closed, reduced to an H2 class and paired with all 26 duals.
A's route: C++ masked residue contraction without materializing R7."""
import sys, time, gc
from fractions import Fraction as F
Fraction_ = lambda v: F(int(v.p), int(v.q))
from variation import Base, combine
from obstruction import mul, add, cech, compute, char
from physics.fterms import dual_vector
from sympy import Matrix, Rational, symbols, expand, rem

lam = F(sys.argv[1]) if len(sys.argv) > 1 else F(0)   # optional shift b -> b + lam (3 a18 + 4 a20)
t0 = time.time()
base = Base('0111'); a = base.A
def el(c0=None, c1=None, c2=None): return [c0 or {}, c1 or {}, c2 or {}]
def mulQ(U, V, out, sgn=1):
    for i in range(3):
        for j in range(3):
            if U[i] and V[j]:
                p = mul(U[i], V[j]); k = i + j
                add(out[k % 3], p, sgn * (2 if k >= 3 else 1))
X1 = F(3, 2)            # X = (3/2) theta  -> component 1
T2 = F(-3, 2)           # T = -(3/2) theta^2 -> component 2
extra = {2: el(combine((a[18], a[20]), (3 * lam, 4 * lam)),
               combine((a[2], a[4]), (X1, X1)),
               combine((a[7], a[17]), (F(5, 2) * T2, T2))),
         3: el(None, combine((a[23],), (-X1,))),
         4: el(combine((a[3], a[5], a[19]), (18, 10, 14)))}
import sympy as sp
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
print('pairing rank', P.rank(), flush=True)
xs = sp.symbols('s0:26'); pc = sp.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i_, j_, k_, l_, c_ = map(sp.Rational, line.split()); pc[i_] += c_ * xs[j_] * xs[k_] * xs[l_]
J = pc.jacobian(xs).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(xs)})
piv = J.rref()[1]                      # pivot columns; J symmetric rank 11
Jpp = J.extract(list(piv), list(piv))
def jsolve(rowvec):
    """closed class delta (as 26 coefficients) with J delta = rowvec, rowvec in the image of J."""
    y = Jpp.LUsolve(sp.Matrix([rowvec[i] for i in piv]))
    d = sp.zeros(26, 1)
    for k_, i_ in enumerate(piv): d[i_] = y[k_]
    assert J * d == sp.Matrix(rowvec), 'not in image of J (cokernel obstruction)'
    return d
def classrows(src):
    return (base.coord(src).T * P).T
def build():
    A = [None, el(combine((a[16], a[21], a[24]), (1, 3, 1)))]
    for n in range(2, 7):
        rhs = el()
        for i in range(1, n): mulQ(A[i], A[n - i], rhs, -1)
        rows = [classrows(c) if c else sp.zeros(26, 1) for c in rhs]
        if any(any(r) for r in rows):
            # class of the source of dA_n = rhs is nonzero: fix it with the closed addition two orders
            # earlier (dA_n source changes by -(a e + e a) ... at order n through J). Report and signal.
            return A, n, rows
        z = [base.solve(c) if c else {} for c in rhs]
        if n in extra:
            for k in range(3): add(z[k], extra[n][k])
        A.append(z)
        print('order', n, 'all three theta-components exact; primitive terms', [len(c) for c in z], round(time.time() - t0), 's', flush=True)
        del rhs; gc.collect()
    return A, None, None
for attempt in range(4):
    A, bad, rows = build()
    if bad is None: break
    print('order', bad, 'class rows (theta components):', [[(j, str(r[j])) for j in range(26) if r[j]] for r in rows], flush=True)
    # In A's reduced map the order-n class contains -J e_{n-2} for the closed addition e at order n-2.
    for k in range(3):
        if any(rows[k]):
            d = jsolve(-rows[k])
            # the class of the source rhs (= -R_n) is -(R_n rows); adding closed e at order n-2 adds +J e to R_n rows
            # so choose e with J e = -(R_n rows) = rows(rhs)... sign fixed empirically below
            add(extra.setdefault(bad - 2, el())[k], combine(base.A, [Fraction_(v) for v in d]))
    print('adjusted addition at order', bad - 2, flush=True)
else:
    raise SystemExit('could not fix lower orders')
rows = []
for k in range(3):
    res = {}
    for i in range(1, 7):
        for p in range(3):
            q = (k - p) % 3
            if A[i][p] and A[7 - i][q]:
                add(res, mul(A[i][p], A[7 - i][q]), 2 if p + q >= 3 else 1)
    w = cech(res); add(w, base.M.delta(res))
    print('theta^%d component: R7 terms %d closed %s' % (k, len(res), not w), round(time.time() - t0), 's', flush=True)
    c = base.coord(res)
    rows.append((c.T * P).T)
    del res, w; gc.collect()
th = symbols('theta')
R = [expand(rows[0][j] + rows[1][j] * th + rows[2][j] * th**2) for j in range(26)]
print('lambda', lam)
print('Serre rows of R7:', [(j, str(r)) for j, r in enumerate(R) if r != 0])
print('<a,R7> = R16 + 3 R21 + R24 =', expand(R[16] + 3 * R[21] + R[24]))
print('done', round(time.time() - t0), 's')
