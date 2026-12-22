"""Agent B independent checks of A's direction-0405 (#861). Own code, not A's script."""
import itertools, sympy as sp
# fields (left-handed Weyl): Q u d L e N ; multiplicities per family
mult = dict(Q=6, u=3, d=3, L=2, e=1, N=1)
y = dict(Q=1, u=-4, d=2, L=-3, e=6, N=0, H=3)      # 6Y
b = dict(Q=1, u=-1, d=-1, L=-3, e=3, N=3, H=0)     # 3(B-L)
D, R = sp.symbols('d r', integer=True)
X = {f: D*y[f] + (R - D)*b[f] for f in y}            # Higgs weight 3d, Q weight r
print("weights:", {f: sp.expand(X[f]) for f in X})
# 1. charges, hydrogen, neutron/electron
Tq = {'u':sp.Rational(1,2), 'd':-sp.Rational(1,2)}
qu = sp.Rational(1,2) + X['Q']/(6*D); qd = -sp.Rational(1,2) + X['Q']/(6*D); qe = -sp.Rational(1,2) + X['L']/(6*D)
print("hydrogen p+e:", sp.simplify(2*qu + qd + qe), " neutron:", sp.factor(qu + 2*qd), " electron:", sp.factor(qe), " nu:", sp.factor(sp.Rational(1,2)+X['L']/(6*D)))
# 2. local anomalies for all (d,r): SU3^2 X, SU2^2 X, X grav, X^3
an = {
 'SU3^2 X': 2*X['Q'] + X['u'] + X['d'],
 'SU2^2 X': 3*X['Q'] + X['L'],
 'grav X': sum(mult[f]*X[f] for f in mult),
 'X^3': sum(mult[f]*X[f]**3 for f in mult),
 'Y^2 X (mixed with hypercharge)': sum(mult[f]*y[f]**2*X[f] for f in mult),
}
print({k: sp.expand(v) for k, v in an.items()})
# 3. smallest nonzero |q_n/q_e| by brute force over the Z6-compatible lattice, d odd, r = 1 mod 6, primitive weights
from math import gcd
from functools import reduce
best = {}
for d in range(1, 60, 2):
    m = None
    for r in range(-4000, 4001):
        if r % 6 != 1 or r == d or r == -d: continue
        w = [int(X[f].subs({D: d, R: r})) for f in X]
        if reduce(gcd, w) != 1: continue
        v = sp.Rational(abs(r - d), abs(r + d))
        m = v if m is None or v < m else m
    best[d] = m
print("min nonzero |qn/qe| for d=1,3,5,7,13,19:", [str(best[k]) for k in (1, 3, 5, 7, 13, 19)])
print("bound 1/(d+1) holds:", all(best[k] >= sp.Rational(1, k + 1) for k in best))
# 4. discrete Z4 anomalies if the order-four symmetry acts as i on every Weyl fermion (fermion number mod 4):
#    Ibanez-Ross style Z4 - X - X condition: sum mult * 1 * X^2 = 0 mod 4 (and Z4-grav-grav: count = 0 mod 2)
cnt = sum(mult.values())
print("Weyl fermions per family", cnt, "x3 families", 3*cnt)
z4xx = sp.expand(3*sum(mult[f]*X[f]**2 for f in mult))
print("3 families * sum X^2 =", z4xx)
bad = [(d, r) for d in range(1, 40, 2) for r in range(-200, 201) if r % 6 == 1 and r != d and int(z4xx.subs({D: d, R: r})) % 4 != 0]
print("(d,r) failing Z4-X-X mod 4 among nonstandard embeddings tested:", len(bad), bad[:5])
