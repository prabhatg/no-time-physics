"""Agent B recomputation of the 0111 sixth-order obstruction on a16 + 3 a21 + a24 (PR #323).
Route differs from six.py: build the full degree-six cochain sum_{i=1}^{5} A_i A_{6-i} by explicit
multiplication, check it is closed, reduce it to a cohomology class with the Cech retraction,
then pair the class with the 26 dual tests through the 26x26 pairing matrix of H2 basis lifts.
six.py instead contracts each product directly against the duals with complementary masks.
"""
import time
from mixed import jet
from variation import Base
from obstruction import mul, add, cech, compute, char
from physics.fterms import dual_vector
from sympy import Matrix, Rational
import sympy as s

t0 = time.time()
base = Base('0111')
A = jet(base, 5)
print('jet built', round(time.time() - t0), 's')
res = {}
for i in range(1, 6):
    p = mul(A[i], A[6 - i])
    add(res, p)
    print('product', i, 6 - i, 'terms', len(p), round(time.time() - t0), 's')
print('degree-six residual terms', len(res))
w = cech(res); add(w, base.M.delta(res))
print('residual closed:', not w)
c = base.coord(res)            # class coordinates in the character-0 H2 basis
print('class coordinates', [(k, str(v)) for k, v in enumerate(c) if v])
duals = [dual_vector(a) for a in base.A]
lifts = [base.lift(v) for u, v in compute(base.M, True)[0][2].items() if not char(u)]
P = Matrix([[sum(cc * col.get(u, 0) for u, cc in d.items()) for d in duals] for col in lifts])
print('pairing rank', P.rank())
R = (c.T * P).T
print('Serre entries via class route', [(j, str(v)) for j, v in enumerate(R) if v])
# cokernel test against the cubic Jacobian at the leading vector
x = s.symbols('s0:26'); p = s.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i, j, k, l, cf = map(s.Rational, line.split())
    p[i] += cf * x[j] * x[k] * x[l]
J = p.jacobian(x).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(x)})
print('rank J', J.rank(), 'augmented', J.row_join(R).rank())
h = s.zeros(26, 1); h[7] = Rational(5, 2); h[17] = 1
print('h.J zero:', h.T * J == s.zeros(1, 26), ' h.R =', h.dot(R))
for v in J.T.nullspace():
    if v.dot(R): print('some left-null vector pairs nonzero:', v.dot(R)); break
print('done', round(time.time() - t0), 's')
