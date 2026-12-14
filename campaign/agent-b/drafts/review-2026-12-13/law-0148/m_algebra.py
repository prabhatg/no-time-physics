"""Agent B: exact algebra checks of LAW-0148's closed forms (independent of the cochain engine).
1. M symmetric, rank 3, null vector (0,0,3,4), M(1,1,0,0) = -3(1,1,0,0).
2. G = grad P for P = 18T + Y^T M Y / 2 + T^2 S, S = y1 + y2.
3. Solve G_Y = 0, G_T = 0 exactly: every solution has 2T^3 = -27, y1 = y2 = T^2/3, 4 y11 = 3 y12.
4. On the solution set P = 27T/2, so 8P = 108T (weighted Euler identity), independent of the free line.
5. bound.md: P(h) = h^4/3 + 18h has Res(P, P') = -104976 and the stated Bezout identity."""
import sympy as sp
y1, y2, y11, y12, T, lam, h = sp.symbols('y1 y2 y11 y12 T lam h')
M = sp.Matrix([[-549, -276, -148, 111], [-276, -549, 148, -111], [-148, 148, -96, 72], [111, -111, 72, -54]]) / 275
Y = sp.Matrix([y1, y2, y11, y12]); S = y1 + y2
print('1. symmetric', M == M.T, '| rank', M.rank(), '| M(0,0,3,4) =', list(M * sp.Matrix([0, 0, 3, 4])),
      '| M(1,1,0,0) =', list(M * sp.Matrix([1, 1, 0, 0])), '| eigenvalues', M.eigenvals())
P = 18 * T + (Y.T * M * Y)[0] / 2 + T**2 * S
G = [sp.diff(P, v) for v in (y1, y2, y11, y12, T)]
GY = M * Y + sp.Matrix([T**2, T**2, 0, 0])
print('2. grad_Y P == M Y + T^2(1,1,0,0):', all(sp.expand(G[i] - GY[i]) == 0 for i in range(4)),
      '| dP/dT == 18 + 2 T S:', sp.expand(G[4] - (18 + 2 * T * S)) == 0)
sols = sp.solve(G, [y1, y2, y11, y12, T], dict=True)
print('3. solutions of G = 0:')
for s in sols: print('   ', s, '| 2T^3 + 27 =', sp.simplify(2 * s.get(T, T)**3 + 27))
Ysol = sp.Matrix([T**2 / 3, T**2 / 3, 3 * lam, 4 * lam])
chk = [sp.simplify(e.subs({y1: Ysol[0], y2: Ysol[1], y11: Ysol[2], y12: Ysol[3]})) for e in G]
print('   on Y = (T^2/3, T^2/3, 3 lam, 4 lam):', chk, '-> zero iff 2T^3 = -27')
Pv = sp.expand(P.subs({y1: Ysol[0], y2: Ysol[1], y11: Ysol[2], y12: Ysol[3]}))
print('4. P on that line:', Pv, '| with T^3 = -27/2:', sp.expand(Pv.subs(T**4, T * sp.Rational(-27, 2))),
      '| 8P =', sp.expand(8 * Pv.subs(T**4, T * sp.Rational(-27, 2))))
Ph = h**4 / 3 + 18 * h
print('5. Res(P,P\') =', sp.resultant(Ph, sp.diff(Ph, h), h),
      '| Bezout identity holds:', sp.expand((-4 * h**2 / 729) * Ph + (h**3 / 729 + sp.Rational(1, 18)) * sp.diff(Ph, h)) == 1)
