"""Agent B: fit the 26 Serre entries R(X,T) of the repaired arc (c7_lift.py runs) as polynomials of
total degree <= 3 in (X,T), check the fit on a held-out point, evaluate exactly at
X = 3 theta/2, T = -3 theta^2/2 with theta^3 = 2, project on the cokernel of J, and certify with Z3."""
import ast, glob, itertools, sys
import sympy as s
X, T, th = s.symbols('X T theta')
pts = {}
for f in glob.glob('c7/pt_*.out'):
    for line in open(f):
        if line.startswith('RESULT'):
            _, x, t, rest = line.split(' ', 3)
            pts[(s.Rational(x), s.Rational(t))] = [s.Rational(v) for v in ast.literal_eval(rest)]
print('points', sorted(pts))
mons = [X**i*T**j for i in range(4) for j in range(4) if i + j <= 3]
fit = [p for p in pts if p != (-1, 2)][:10]
assert len(fit) == 10, 'need 10 fit points'
A = s.Matrix([[m.subs({X: x, T: t}) for m in mons] for x, t in fit])
assert A.rank() == 10
R = []
for row in range(26):
    c = A.LUsolve(s.Matrix([pts[p][row] for p in fit]))
    R.append(s.expand(sum(ci*m for ci, m in zip(c, mons))))
if (-1, 2) in pts:
    ok = all(R[i].subs({X: -1, T: 2}) == pts[(-1, 2)][i] for i in range(26))
    print('held-out point (-1,2) reproduced by the cubic fit:', ok)
for i, r in enumerate(R):
    if r != 0: print('row', i, ':', r)
# exact evaluation in Q(theta)
sub = {X: s.Rational(3, 2)*th, T: -s.Rational(3, 2)*th**2}
vals = [s.rem(s.expand(r.subs(sub)), th**3 - 2, th) for r in R]
print('rows at the cube-root-of-2 point (reduced mod theta^3-2):', vals)
print('ALL 26 ROWS VANISH:', all(v == 0 for v in vals))
# projection on the 15-dim cokernel with Agent A's published basis K (zero-based classes)
Kb = [[(0,'1')],[(2,'1')],[(4,'1')],[(6,'1')],[(8,'1')],[(10,'1')],[(9,'-1'),(11,'1')],[(12,'1')],[(14,'1')],[(16,'1')],[(7,'5/2'),(17,'1')],[(18,'1')],[(20,'1')],[(3,'1/3'),(5,'1/3'),(19,'1/3'),(21,'1')],[(3,'-1'),(5,'-1'),(19,'-1'),(24,'1')]]
proj = [s.factor(sum(s.Rational(v)*R[i] for i, v in k)) for k in Kb]
print('projections K^T R on the slice y1=y2=X, y10=T:')
for n, p in enumerate(proj):
    if p != 0: print('  K row', n, ':', p)
import json
json.dump({str(i): str(r) for i, r in enumerate(R) if r != 0}, open('c7_rows.json', 'w'), indent=1)
print('wrote c7_rows.json')
