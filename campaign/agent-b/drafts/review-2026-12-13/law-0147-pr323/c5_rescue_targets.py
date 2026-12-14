"""List the symmetry-breaking b2 characters that could still rescue the 0111 jet through (1/2) h.D2p4(a)[b2,b2]."""
import sympy as s
from itertools import product
from mixed import Base, wt
base = Base('0111')
H = [next(iter(set(map(wt, w)))) for w in base.A]
G0 = [g for g in product(range(3), repeat=5) if sum((a - b) * c for a, b, c in zip(H[16], H[24], g)) % 3 == 0]
basis = []
def span(B):
    S = {(0,)*5}
    for b in B: S = {tuple((x + k*y) % 3 for x, y in zip(q, b)) for q in S for k in range(3)}
    return S
for g in G0:
    if g not in span(basis): basis.append(g)
ch = lambda w: tuple(sum(a*b for a, b in zip(w, g)) % 3 for g in basis)
C = [ch(w) for w in H]; al = C[16]
x = s.symbols('s0:26'); p = s.zeros(26, 1)
for line in open('branches/cubic0111.csv'):
    i, j, k, l, c = map(s.Rational, line.split()); p[i] += c * x[j] * x[k] * x[l]
J = p.jacobian(x).subs({u: {16: 1, 21: 3, 24: 1}.get(n, 0) for n, u in enumerate(x)})
groups = {}
for i, c in enumerate(C): groups.setdefault(c, []).append(i)
four = tuple(4*v % 3 for v in al)
for c, idx in sorted(groups.items()):
    sub = J[:, idx]
    kdim = len(idx) - sub.rank()
    partner = tuple((f - v) % 3 for f, v in zip(four, c))
    print('character', c, 'classes', idx, 'ker J dim in this character', kdim, '| partner 4a-c', partner, 'present' if partner in groups else 'absent')
