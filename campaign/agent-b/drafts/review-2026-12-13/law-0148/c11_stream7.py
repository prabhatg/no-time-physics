"""Agent B: order-seven pairing at a second point of a LAW-0148 branch, streamed (PR #332 predicts
<a,R7> = 108 T = -162 theta^2 on every sixth-order solution with T = -3 theta^2/2).
Point: y1 = y2 = X = (3/2) theta, y10 = T = -(3/2) theta^2, (y11, y12) = (3q, 4q),
plus optional rational passive coordinates. Coefficients in Q(theta), theta^3 = 2, stored as three
rational cochains. Orders 2..6 are built by full products; any nonzero class must lie in im J and is
repaired by a closed addition two orders earlier (build restarts). Order seven is never materialized:
each product A_i[p] * chunk(A_{7-i}[q]) is evaluated against the raw Serre residue of the 26 duals
and discarded (A's suggestion on #332; valid because the residue is linear and kills exact terms,
checked against the reduced pairing on every nonzero lower class met during the build).
Usage: c11_stream7.py q [y0 y3 y4 y6 y7 y8 y9 y14]"""
import sys, time, gc
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, compute, char
from physics.fterms import dual_vector
import sympy as sp
t0 = time.time()
q = F(sys.argv[1]); pas = [F(v) for v in sys.argv[2:10]] + [F(0)] * (8 - len(sys.argv[2:10]))
y0, y3, y4, y6, y7, y8, y9, y14 = pas
base = Base('0111'); a = base.A
def el(): return [{}, {}, {}]
def vec(d): return [F(d.get(i, 0)) for i in range(26)]
def vec2coch(v):
    idx = [i for i in range(26) if v[i]]
    return combine([a[i] for i in idx], [v[i] for i in idx]) if idx else {}
rat = {0: y0, 6: y3, 8: y4, 10: -y4, 9: -y6, 11: y6, 12: y7, 14: y8, 16: y9, 18: 3 * q, 20: 4 * q}
for i, c in {3: F(1), 5: F(1), 19: F(1), 21: F(3)}.items(): rat[i] = rat.get(i, 0) + c * y14   # y13 = 3 y14
for i, c in {3: -1, 5: -1, 19: -1, 24: 1}.items(): rat[i] = rat.get(i, 0) + c * y14
X1, T2 = F(3, 2), F(-3, 2)
extra = {2: [vec2coch(vec(rat)), vec2coch(vec({2: X1, 4: X1})), vec2coch(vec({7: F(5, 2) * T2, 17: T2}))]}
def mulQ(U, V, out, sgn=1):
    for i in range(3):
        for j in range(3):
            if U[i] and V[j]:
                add(out[(i + j) % 3], mul(U[i], V[j]), sgn * (2 if i + j >= 3 else 1))
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = sp.Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
xs = sp.symbols('s0:26'); pc = sp.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i_, j_, k_, l_, c_ = map(sp.Rational, line.split()); pc[i_] += c_ * xs[j_] * xs[k_] * xs[l_]
J = pc.jacobian(xs).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(xs)})
piv = J.rref()[1]; Jpp = J.extract(list(piv), list(piv))
def jsolve(r):
    s = Jpp.LUsolve(sp.Matrix([r[i] for i in piv])); d = [F(0)] * 26
    for k_, i_ in enumerate(piv): d[i_] = F(int(sp.fraction(s[k_])[0]), int(sp.fraction(s[k_])[1]))
    assert J * sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in d]) == sp.Matrix(r), 'cokernel obstruction'
    return d
def raw(src): return [sum(cc * src.get(u, 0) for u, cc in d.items()) for d in duals]
for attempt in range(5):
    A = [None, [combine((a[16], a[21], a[24]), (1, 3, 1)), {}, {}]]; bad = None
    for n in range(2, 7):
        R = el()
        for i in range(1, n): mulQ(A[i], A[n - i], R)
        rows = [(base.coord(c).T * P).T if c else sp.zeros(26, 1) for c in R]
        if any(any(r) for r in rows):
            ok = all([sp.Rational(str(v)) for v in raw(R[k])] == list(rows[k]) for k in range(3))
            print('order', n, 'class rows', [[(j, str(r[j])) for j in range(26) if r[j]] for r in rows], '| raw residue agrees', ok, flush=True)
            for k in range(3):
                if any(rows[k]):
                    extra.setdefault(n - 2, el()); add(extra[n - 2][k], vec2coch(jsolve(list(rows[k]))))
            bad = n; break
        z = [base.solve({u: -v for u, v in c.items()}) if c else {} for c in R]
        if n in extra:
            for k in range(3): add(z[k], extra[n][k])
        A.append(z); print('order', n, 'exact, primitive terms', [len(c) for c in z], round(time.time() - t0), 's', flush=True)
        del R; gc.collect()
    if bad is None: break
    print('repaired order', bad, 'at order', bad - 2, flush=True)
else:
    raise SystemExit('could not repair')
tot = [[F(0)] * 26 for _ in range(3)]
CH = 60000
for i in range(1, 7):
    for p in range(3):
        if not A[i][p]: continue
        for qq in range(3):
            V = A[7 - i][qq]
            if not V: continue
            keys = list(V)
            for s0 in range(0, len(keys), CH):
                piece = mul(A[i][p], {u: V[u] for u in keys[s0:s0 + CH]})
                f = 2 if p + qq >= 3 else 1
                rv = raw(piece)
                for j in range(26): tot[(p + qq) % 3][j] += f * rv[j]
                del piece
        gc.collect()
    print('streamed products with A_%d done' % i, round(time.time() - t0), 's', flush=True)
th = sp.symbols('theta')
Rr = [sp.expand(sp.Rational(str(tot[0][j])) + sp.Rational(str(tot[1][j])) * th + sp.Rational(str(tot[2][j])) * th**2) for j in range(26)]
print('point q =', q, 'passive (y0,y3,y4,y6,y7,y8,y9,y14) =', [str(v) for v in pas])
print('raw Serre rows of R7:', [(j, str(r)) for j, r in enumerate(Rr) if r != 0])
print('<a,R7> = R16 + 3 R21 + R24 =', sp.expand(Rr[16] + 3 * Rr[21] + Rr[24]), '  (prediction -162*theta**2)')
print('done', round(time.time() - t0), 's')
