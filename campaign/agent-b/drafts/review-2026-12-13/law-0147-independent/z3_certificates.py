"""Agent B: Z3 4.15.4 queries on Agent B's own fitted sixth-order rows (c7_rows.json)."""
import json, sympy as s
from z3 import Reals, Ints, SolverFor, Solver, sat, unsat, Or, And, Not, ForAll, Implies
rows = {int(k): s.sympify(v) for k, v in json.load(open('c7_rows.json')).items()}
X, T = s.symbols('X T')
x, t = Reals('x t')
def toz3(e):
    p = s.Poly(e, X, T); terms = []
    for (i, j), c in p.terms():
        c = s.Rational(c)
        from z3 import RealVal
        m = RealVal(f'{c.p}/{c.q}')
        for _ in range(i): m = m * x
        for _ in range(j): m = m * t
        terms.append(m)  # explicit products: z3 leaves 0**0 uninterpreted
    return sum(terms)
eqs = [toz3(r) == 0 for r in rows.values()]
def check(name, expected, *cs):
    S = SolverFor('QF_NRA'); S.add(*cs); r = S.check()
    print(name, r, '(expected %s)' % expected); assert r == expected
    return S
S = check('all 26 rows can vanish on the slice', sat, *eqs)
m = S.model(); print('  witness x =', m[x], ' t =', m[t])
check('every real zero satisfies 2t^3=-27 and t^2=3x', unsat, *eqs, Or(2*t*t*t != -27, t*t != 3*x))
check('a real zero exists with 2t^3=-27 (consistency)', sat, *eqs, 2*t*t*t == -27)
check('the real zero is unique (x>0, t<0)', unsat, *eqs, Or(x <= 0, t >= 0))
check('no zero without the T coefficient (t=0)', unsat, *eqs, t == 0)
check('no zero without the X coefficient (x=0)', unsat, *eqs, x == 0)
l, q, r = Ints('l q r')
def b(l, q, r):
    # SU(3)^3: -9 from gauge, +9 from three 27s, +3 per pair at each of its two nodes
    return (-9 + 9 + 3*q + 3*r, -9 + 9 + 3*l + 3*q, -9 + 9 + 3*l + 3*r)
S = Solver(); bc, bl, br = b(l, q, r)
S.add(Not(And(bc == 3*(q+r), bl == 3*(l+q), br == 3*(l+r)))); print('b formula counterexample', S.check()); assert S.check() == unsat
print('b(3,2,2) =', [s.sympify(str(v)) for v in b(3, 2, 2)])
