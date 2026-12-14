"""Agent B (streamed variant c10s: degree-six rows by raw residue in chunks, to fit memory): independent test of LAW-0148's sixth-order gradient G on the full 13-dimensional
space of second-order coefficients (Agent A's PR #332, README section 2).
Tangent a = a16 + 3 a21 + a24 at fixed 0111. Second coefficient b = K y with y in A's kernel basis
(y5 = -y4, y13 = 3 y14 imposed). Lower orders are repaired only by closed additions found by
solving J e = (class rows) on J's pivot minor, never by A's formulas. The positive degree-six
source sum A_i A_{6-i} is built by full products, checked closed and reduced; its Serre rows r
are projected to G = N^T K^T r and compared with A's closed form
  G_Y = M Y + (1,1,0,0) T^2,  G_T = 18 + 2 T (y1 + y2),  all other entries 0,
  Y = (y1, y2, y11, y12), T = y10.
It also evaluates the raw residue functional on the unreduced source, to validate the streamed
pairing used for order seven. Rational arithmetic only.
Usage: c10_general.py y0 y1 y2 y3 y4 y6 y7 y8 y9 y10 y11 y12 y14"""
import sys, time
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, cech, compute, char
from physics.fterms import dual_vector
import sympy as sp
t0 = time.time()
z = [F(v) for v in sys.argv[1:14]]
names = ['y0','y1','y2','y3','y4','y6','y7','y8','y9','y10','y11','y12','y14']
y = dict(zip(names, z)); y['y5'] = -y['y4']; y['y13'] = 3 * y['y14']
base = Base('0111'); a = base.A
e = lambda i: {i: F(1)}
Kcols = {'y0': {0: 1}, 'y1': {2: 1}, 'y2': {4: 1}, 'y3': {6: 1}, 'y4': {8: 1}, 'y5': {10: 1},
         'y6': {9: -1, 11: 1}, 'y7': {12: 1}, 'y8': {14: 1}, 'y9': {16: 1},
         'y10': {7: F(5, 2), 17: 1}, 'y11': {18: 1}, 'y12': {20: 1},
         'y13': {3: F(1, 3), 5: F(1, 3), 19: F(1, 3), 21: 1}, 'y14': {3: -1, 5: -1, 19: -1, 24: 1}}
order = ['y%d' % i for i in range(15)]
bvec = [F(0)] * 26
for k in order:
    for i, c in Kcols[k].items(): bvec[i] += F(c) * y[k]
def vec2coch(v): 
    idx = [i for i in range(26) if v[i]]
    return combine([a[i] for i in idx], [v[i] for i in idx]) if idx else {}
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = sp.Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
xs = sp.symbols('s0:26'); pc = sp.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i_, j_, k_, l_, c_ = map(sp.Rational, line.split()); pc[i_] += c_ * xs[j_] * xs[k_] * xs[l_]
J = pc.jacobian(xs).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(xs)})
assert J == J.T and J.rank() == 11
Kmat = sp.Matrix([[sp.Rational(str(F(Kcols[k].get(i, 0)))) for k in order] for i in range(26)])
assert J * Kmat == sp.zeros(26, 15)
piv = J.rref()[1]; Jpp = J.extract(list(piv), list(piv))
def jsolve(rv):
    s = Jpp.LUsolve(sp.Matrix([rv[i] for i in piv])); d = [F(0)] * 26
    for k_, i_ in enumerate(piv): d[i_] = F(int(sp.fraction(s[k_])[0]), int(sp.fraction(s[k_])[1]))
    assert J * sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in d]) == sp.Matrix(rv), 'cokernel obstruction'
    return d
def rows_of(src): return (base.coord(src).T * P).T
def raw(src): return [sum(cc * src.get(u, 0) for u, cc in d.items()) for d in duals]
extra = {2: vec2coch(bvec)}
for attempt in range(3):
    A = [None, combine((a[16], a[21], a[24]), (1, 3, 1))]; bad = None
    for n in range(2, 6):
        R = {}
        for i in range(1, n): add(R, mul(A[i], A[n - i]))
        r = rows_of(R)
        if any(r):
            print('order', n, 'positive-source class rows', [(j, str(r[j])) for j in range(26) if r[j]],
                  '| raw residue agrees:', [sp.Rational(str(v)) for v in raw(R)] == list(r), flush=True)
            d = jsolve(r)   # adding closed e at order n-2 changes the positive source class by -J e
            extra.setdefault(n - 2, {}); add(extra[n - 2], vec2coch(d)); bad = n; break
        zc = base.solve({k: -v for k, v in R.items()})
        if n in extra: add(zc, extra[n])
        A.append(zc); print('order', n, 'exact, primitive terms', len(zc), round(time.time() - t0), 's', flush=True)
    if bad is None: break
    print('repaired order', bad, 'with a closed addition at order', bad - 2, flush=True)
import gc
rr = [F(0)] * 26; CH = 50000
for i in range(1, 6):
    V = A[6 - i]; keys = list(V)
    for s0 in range(0, len(keys), CH):
        piece = mul(A[i], {u: V[u] for u in keys[s0:s0 + CH]})
        rv = raw(piece)
        for j in range(26): rr[j] += rv[j]
        del piece
    gc.collect(); print('streamed products with A_%d done' % i, round(time.time() - t0), 's', flush=True)
r = sp.Matrix([sp.Rational(str(v)) for v in rr])
print('degree-six rows by streamed raw residue (validated equal to the reduced pairing on closed sources at order 5):', [(j, str(r[j])) for j in range(26) if r[j]])
KtR = Kmat.T * r
G = {k: KtR[i] for i, k in enumerate(order)}
G['y4'] = KtR[4] - KtR[5]; G['y14'] = KtR[14] + 3 * KtR[13]
M = sp.Matrix([[-549, -276, -148, 111], [-276, -549, 148, -111], [-148, 148, -96, 72], [111, -111, 72, -54]]) / 275
Q = lambda v: sp.Rational(v.numerator, v.denominator)
Y = sp.Matrix([Q(y['y1']), Q(y['y2']), Q(y['y11']), Q(y['y12'])]); T = Q(y['y10'])
pred = {k: 0 for k in names}
GY = M * Y + sp.Matrix([T**2, T**2, 0, 0])
for k, v in zip(['y1', 'y2', 'y11', 'y12'], GY): pred[k] = v
pred['y10'] = 18 + 2 * T * (Y[0] + Y[1])
print('point', {k: str(y[k]) for k in names})
for k in names: print('  G[%s] = %s   A predicts %s   %s' % (k, G[k], pred[k], 'OK' if sp.simplify(G[k] - pred[k]) == 0 else 'MISMATCH'))
print('ALL MATCH' if all(sp.simplify(G[k] - pred[k]) == 0 for k in names) else 'SOME MISMATCH')
print('cokernel rows K^T r (all 15):', [str(v) for v in KtR])
print('done', round(time.time() - t0), 's')
