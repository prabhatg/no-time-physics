"""Agent B: symbolic audit of the weighted Euler step in LAW-0149 moving.md (independent of A's code).
Weights: 1 for T, X0, Y0, b01, b10; 2 for Y = (z1, z2, z10, z11), X1, Y1, b22, b33, n.
P7 = generic weight-3 polynomial in the shape variables (v, n). U8 = generic weight-4 polynomial in (v, n).
P8 = 18T + Y^T H Y / 2 + T^2 (z1 + z2 - X1/3) + (n - b01 b10) l^T Y + U8.
Checks: (1) E P8 = 4 P8 - 54 T identically; (2) w-weighted Euler vector contracted with Hess P7 equals
(3 - w_j) dP7/dx_j identically, so it vanishes where grad P7 = 0; (3) hence at any point with
grad P7 = 0 and grad P8 + Hess(P7) v1 = 0 (v1 arbitrary, zero outside the eight tangents):
P7 = 0, 4 P8 = 54 T, dP8/dT = 18 + 2T(z1 + z2 - X1/3) = 0, so T != 0 and 8 P8 = 108 T.
(4) Counter-control: adding a forbidden constant c to P8 changes 8P8 to 108T + 8c... shown symbolically."""
import itertools, sympy as sp
T, X0, Y0, b01, b10 = sp.symbols('T X0 Y0 b01 b10')
z1, z2, z10, z11, X1, Y1, b22, b33, n = sp.symbols('z1 z2 z10 z11 X1 Y1 b22 b33 n')
w = {T: 1, X0: 1, Y0: 1, b01: 1, b10: 1, z1: 2, z2: 2, z10: 2, z11: 2, X1: 2, Y1: 2, b22: 2, b33: 2, n: 2}
shape = [X0, X1, Y0, Y1, b01, b10, b22, b33, n]
tang = [X0, X1, Y0, Y1, b01, b10, b22, b33]
def generic(vars_, weight, name):
    terms, cs = 0, []
    for deg in range(1, weight + 1):
        for mono in itertools.combinations_with_replacement(vars_, deg):
            if sum(w[v] for v in mono) == weight:
                c = sp.Symbol('%s%d' % (name, len(cs))); cs.append(c); terms += c * sp.Mul(*mono)
    return terms, cs
P7, c7 = generic(shape, 3, 'p'); U8, c8 = generic(shape, 4, 'u')
H = sp.Matrix([[-549, -276, -148, 111], [-276, -549, 148, -111], [-148, 148, -96, 72], [111, -111, 72, -54]]) / 275
l = sp.Matrix([-31, 31, -32, 24]) / 55
Y = sp.Matrix([z1, z2, z10, z11])
P8 = 18 * T + (Y.T * H * Y)[0] / 2 + T**2 * (z1 + z2 - X1 / 3) + (n - b01 * b10) * (l.T * Y)[0] + U8
allv = list(w)
E = lambda f: sum(w[v] * v * sp.diff(f, v) for v in allv)
print('generic P7 terms', len(c7), '| generic U8 terms', len(c8))
print('(1) E P8 - (4 P8 - 54 T) == 0:', sp.expand(E(P8) - (4 * P8 - 54 * T)) == 0)
ok = all(sp.expand(sum(w[v] * v * sp.diff(P7, v, u) for v in allv) - (3 - w[u]) * sp.diff(P7, u)) == 0 for u in allv)
print('(2) x_w^T Hess P7 == (3 - w) * grad P7 componentwise:', ok)
print('(2b) E P7 == 3 P7:', sp.expand(E(P7) - 3 * P7) == 0)
v1 = {u: sp.Symbol('v1_' + str(u)) for u in tang}
stat = {u: sp.diff(P8, u) + sum(sp.diff(P7, u, x) * v1[x] for x in tang) for u in allv}
contr = sp.expand(sum(w[u] * u * stat[u] for u in allv))
gradP7 = {u: sp.diff(P7, u) for u in allv}
resid = sp.expand(contr - (4 * P8 - 54 * T) - sum((3 - w[x]) * gradP7[x] * v1[x] for x in tang))
print('(3) sum_u w_u x_u [dP8 + Hess P7 v1]_u == 4P8 - 54T + sum (3-w) dP7 v1 :', resid == 0)
print('    so where grad P7 = 0 and the stationarity holds: 4 P8 = 54 T and 8 P8 = 108 T')
print('    T-row of stationarity (P7 has no T):', sp.expand(stat[T]), '-> T != 0')
cst = sp.Symbol('c')
print('(4) control: with an extra constant c, E(P8+c) - (4(P8+c) - 54T) =', sp.expand(E(P8 + cst) - (4 * (P8 + cst) - 54 * T)),
      '(nonzero, so the forbidden constant would break the identity, as A says)')
