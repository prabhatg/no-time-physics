"""Agent B independent check of the repaired 0111 jet from #323 head f38b870a.
For rational (X,T) build the Maurer-Cartan arc with closed additions
  order 2: X(a2+a4) + T(5/2 a7 + a17)
  order 3: -X a23
  order 4: 18 a3 + 10 a5 + 14 a19
and zero additions at orders 5,6, solving dA_n = -sum A_i A_{n-i} with the shared solver.
The degree-six residual is formed by full multiplication (not six.py's masked contraction),
checked closed, reduced to a class, and paired with the 26 dual tests.
Output: the 26 Serre entries, which are a polynomial of degree <=3 in (X,T)."""
import sys, time
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, cech, compute, char
from physics.fterms import dual_vector
from sympy import Matrix

X, T = F(sys.argv[1]), F(sys.argv[2])
t0 = time.time()
base = Base('0111'); a = base.A
A = [None, combine((a[16], a[21], a[24]), (1, 3, 1))]
extra = {2: combine((a[2], a[4], a[7], a[17]), (X, X, F(5, 2) * T, T)),
         3: combine((a[23],), (-X,)),
         4: combine((a[3], a[5], a[19]), (18, 10, 14))}
for n in range(2, 6):
    rhs = {}
    for i in range(1, n): add(rhs, mul(A[i], A[n - i]), -1)
    z = base.solve(rhs)          # asserts the order-n class vanishes
    if n in extra: add(z, extra[n])
    A.append(z)
    print('order', n, 'class zero, terms', len(z), round(time.time() - t0), 's', flush=True)
res = {}
for i in range(1, 6): add(res, mul(A[i], A[6 - i]))
w = cech(res); add(w, base.M.delta(res))
print('degree-six residual terms', len(res), 'closed', not w)
c = base.coord(res)
duals = [dual_vector(v) for v in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
R = (c.T * P).T
print('pairing rank', P.rank())
print('RESULT', X, T, [str(v) for v in R])
print('done', round(time.time() - t0), 's')
