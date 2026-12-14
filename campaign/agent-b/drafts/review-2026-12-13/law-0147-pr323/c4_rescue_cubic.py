"""Cubic-level part of the symmetry-breaking rescue at 0111, a = a16 + 3 a21 + a24.
Kuranishi map in dual coordinates: kappa = p3 + p4 + p5 + p6 + ..., p3 from cubic0111.csv.
Arc u = t a + t^2 b2 + t^3 b3 + t^4 b4. With p4(a) = p5(a) = 0 (six.log) and h.J = 0:
 order 4: J b2 = 0
 order 5: J b3 + (1/2) D2p3(a)[b2,b2] + Dp4(a)[b2] = 0
 order 6 along h: h.(D2p3(a)[b2,b3] + p3(b2) + (1/2) D2p4(a)[b2,b2] + Dp4(a)[b3] + Dp5(a)[b2]) + h.R6 = 0
Symmetry (c3) kills h.Dp4(a)[b3] and h.Dp5(a)[b2]. Here: does the known cubic alone give h a
nonzero handle? Test the bilinear form h.D2p3(a)[b2,k] on ker J x ker J and h.p3 on ker J."""
import sympy as s
x = s.symbols('s0:26'); p = s.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i, j, k, l, c = map(s.Rational, line.split())
    p[i] += c * x[j] * x[k] * x[l]
a = {u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(x)}
J = p.jacobian(x).subs(a)
h = s.zeros(26, 1); h[7] = s.Rational(5, 2); h[17] = 1
assert h.T * J == s.zeros(1, 26)
K = J.nullspace(); print('dim ker J', len(K))
L = J.T.nullspace(); print('dim coker J', len(L))
hp = (h.T * p)[0]
Hh = s.hessian(hp, x).subs(a)            # h . D2p3(a)[.,.]
KM = s.Matrix.hstack(*K)
B = KM.T * Hh * KM
print('rank of h.D2p3(a) on ker J x ker J:', B.rank())
y = s.symbols('y0:%d' % len(K))
b2 = KM * s.Matrix(y)
cub = s.expand(hp.subs(dict(zip(x, b2))))
print('h.p3 restricted to ker J is zero:', cub == 0)
# order-5 cokernel conditions from the cubic alone (Dp4(a)[b2] unknown, added later)
q5 = [s.expand((l.T * (s.hessian((l.T*p)[0], x).subs(a)))[0]) for l in []]
Q5 = []
for l in L:
    Hl = s.hessian((l.T * p)[0], x).subs(a)
    Q5.append(s.expand((b2.T * Hl * b2)[0] / 2))
print('nonzero order-5 cokernel quadrics from cubic alone:', sum(1 for q in Q5 if q != 0), 'of', len(Q5))
# b3 forced by order 5 (cubic part): J b3 = -(1/2) D2p3(a)[b2,b2]; h.D2p3(a)[b2,ker J] = 0 so the choice is irrelevant
src = s.zeros(26, 1)
for i in range(26):
    Hi = s.hessian(p[i], x).subs(a)
    src[i] = -s.expand((b2.T * Hi * b2)[0] / 2)
# particular solution of J b3 = src via pseudo-inverse on a full-rank row selection
Jp = J.pinv()
b3 = s.simplify(Jp * src)
assert s.simplify(J * b3 - src) == s.zeros(26, 1)
f3 = s.expand((b2.T * Hh * b3)[0] + cub)
print('cubic-level order-6 handle f3(b2) on ker J is zero:', f3 == 0)
if f3 != 0:
    print('f3 =', f3)
