"""Agent B (order-five streamed variant, joint7b5.py): the full order-five product does not fit in 16 GB at this
tangent, so orders 2-4 are built and the order-five class is streamed against the raw Serre residue.
Original purpose: independent cochain check of A's PR #336 seventh separator (seventh.md):
M(sigma) = U^T R7 = M0 + sigma * grad_f G, G = r x^2 v y^2 / 9, at the LAW-0150 balanced point
(x=y=1, r=6, v=k=3, u0=u6=u8=W=0) with A's printed additions b, c, d (q = 0) and a moving complex
structure Y1 = sigma t^2 (all other shape coefficients zero).  Agent B's own joint jet:
  R_n = sum_i A_i A_{n-i} + sigma * U_Y1(A_{n-2}),   A_n = -primitive(R_n) + closed additions,
built on the shared cochain library (variation.py / obstruction.py), not A's joint.cpp tables.
Classes at orders <= 6 that lie in im J are repaired by a pivot solve two orders earlier; any class
outside im J is reported (that would contradict A's claim U^T Z = 0 identically).
Order seven is streamed against the raw Serre residue of the 26 duals, then projected with U.
A predicts sigma = 0: (0,0,0,53,-14/3,7,-149/2,-16,-177/2), <a,R7> = -218;
          sigma = 24: (0,0,0,53,10/3,7,43/2,0,15/2).
Usage: joint7b.py sigma"""
import sys, time, gc
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, compute, char
from physics.fterms import dual_vector
import sympy as sp
t0 = time.time(); sig = F(sys.argv[1])
base = Base('0111'); a = base.A; UY1 = base.pars['Y1']
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = sp.Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
xs = sp.symbols('s0:26'); pc = sp.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i_, j_, k_, l_, c_ = map(sp.Rational, line.split()); pc[i_] += c_ * xs[j_] * xs[k_] * xs[l_]
cs = sp.symbols('u0 u6 u8 W r k x v y'); u0, u6, u8, W, r, k, x, v, y = cs
asym = sp.zeros(26, 1)
for sl, e in {0: u0, 6: u6, 8: u8, 10: -u8, 11: W, 9: -W, 12: r, 14: k, 16: x, 18: v, 20: 4*x*v/(3*y), 21: 3*y, 24: y}.items(): asym[sl] = e
pt = {u0: 0, u6: 0, u8: 0, W: 0, r: 6, k: 3, x: 1, v: 3, y: 1}
U = asym.jacobian(cs).subs(pt); av = [F(str(e)) for e in asym.subs(pt)]
J = pc.jacobian(xs).subs(dict(zip(xs, [sp.Rational(str(e)) for e in av])))
piv = J.rref()[1]; Jpp = J.extract(list(piv), list(piv))
def jsolve(rr):
    s = Jpp.LUsolve(sp.Matrix([rr[i] for i in piv])); d = [F(0)] * 26
    for k_, i_ in enumerate(piv):
        n_, dd = sp.fraction(s[k_]); d[i_] = F(int(n_), int(dd))
    if J * sp.Matrix([sp.Rational(str(e)) for e in d]) != sp.Matrix(rr): return None
    return d
def vec2coch(vv):
    idx = [i for i in range(26) if vv[i]]
    return combine([a[i] for i in idx], [vv[i] for i in idx]) if idx else {}
def V(d): return [F(d.get(i, 0)) for i in range(26)]
bA = V({2: -3, 4: -3, 7: F(-15, 2), 8: F(-40, 3), 9: -2, 17: 18, 23: 4})
cA = V({3: 1, 5: 1, 7: F(-476, 3), 8: F(1, 2), 19: -14, 21: -39, 22: F(-8, 3), 23: F(-3, 2)})
dA = V({1: 105, 3: F(1703, 6), 5: F(1547, 6), 7: F(-1801, 2), 9: F(-238, 11), 13: F(186, 11), 15: F(-474, 55),
        19: F(1649, 6), 22: F(-13, 2), 23: F(83, 11), 25: F(-1194, 55)})
extra = {2: vec2coch(bA), 3: vec2coch(cA), 4: vec2coch(dA)}
def raw(src): return [sum(cc * src.get(u, 0) for u, cc in d.items()) for d in duals]
for attempt in range(8):
    A = [None, vec2coch(av)]; bad = None
    for n in range(2, 5):
        R = {}
        for i in range(1, n): add(R, mul(A[i], A[n - i]))
        if n >= 3 and sig: add(R, UY1.delta(A[n - 2]), sig)
        rows = (base.coord(R).T * P).T if R else sp.zeros(26, 1)
        if any(rows):
            print('order', n, 'class rows', [(j, str(rows[j])) for j in range(26) if rows[j]], flush=True)
            d = jsolve(list(rows))
            if d is None:
                print('order', n, 'class NOT in im J; U^T class =', list(U.T * rows), flush=True); raise SystemExit(1)
            if n - 2 < 2: print('cannot repair below order 2'); raise SystemExit(1)
            add(extra[n - 2], vec2coch(d)) if n - 2 in extra else extra.__setitem__(n - 2, vec2coch(d))
            bad = n; break
        z = base.solve({u: -c for u, c in R.items()}) if R else {}
        if n in extra: add(z, extra[n])
        A.append(z); print('order', n, 'exact, primitive terms', len(z), round(time.time() - t0), 's', flush=True)
        del R; gc.collect()
    if bad is None: break
    print('repaired order', bad, 'at order', bad - 2, flush=True)
else: raise SystemExit('could not repair')
tot = [F(0)] * 26; CH = 40000
def stream(Lc, Rc, f=1):
    keys = list(Rc)
    for s0 in range(0, len(keys), CH):
        piece = mul(Lc, {u: Rc[u] for u in keys[s0:s0 + CH]}); rv = raw(piece)
        for j in range(26): tot[j] += f * rv[j]
        del piece
for i in range(1, 5):
    stream(A[i], A[5 - i]); gc.collect(); print('streamed A_%d A_%d' % (i, 5 - i), round(time.time() - t0), 's', flush=True)
if sig:
    rv = raw(UY1.delta(A[3]))
    for j in range(26): tot[j] += sig * rv[j]
R5 = sp.Matrix([sp.Rational(str(e)) for e in tot])
print('sigma =', sig)
print('order-five class rows (raw residue):', [(j, str(R5[j])) for j in range(26) if R5[j]])
print('U^T R5:', [str(e) for e in U.T * R5])
print('done', round(time.time() - t0), 's')
