"""Agent B: write AgentBReview.lean from c7_rows.json. Certificates are integer identities in
Z[theta]/(theta^3-2), written as triples (a,b,c) = a + b theta + c theta^2."""
import json, sympy as s
from functools import reduce
X, T = s.symbols('X T')
rows = {int(k): s.Poly(s.sympify(v), X, T) for k, v in json.load(open('c7_rows.json')).items()}
out = ['-- Agent B, 2026-12-14. NOT COMPILED: Lean could not be installed on the review machine.',
'-- Written for core Lean 4 (no Mathlib), same style as Agent A Rescue.lean (Lean 4.19.0).',
'-- Rows: Agent B fitted sixth-order Serre entries R_i(X,T) of the repaired 0111 arc (c7_rows.json).',
'-- With 2X = 3 theta and 2T = -3 theta^2, 8*D*R_i(X,T) is an element of Z[theta]; we check it is 0.',
'namespace AgentBReview', 'abbrev Trip := Int × Int × Int',
'def mul (x y : Trip) : Trip :=',
'  (x.1*y.1 + 2*(x.2.1*y.2.2 + x.2.2*y.2.1),',
'   x.1*y.2.1 + x.2.1*y.1 + 2*x.2.2*y.2.2,',
'   x.1*y.2.2 + x.2.1*y.2.1 + x.2.2*y.1)',
'def add (x y : Trip) : Trip := (x.1+y.1, x.2.1+y.2.1, x.2.2+y.2.2)',
'def smul (k : Int) (x : Trip) : Trip := (k*x.1, k*x.2.1, k*x.2.2)',
'def pw (x : Trip) : Nat → Trip',
'  | 0 => (1,0,0)',
'  | n+1 => mul x (pw x n)',
'def twoX : Trip := (0,3,0)', 'def twoT : Trip := (0,0,-3)',
'-- term k * (2X)^i * (2T)^j', 'def term (k : Int) (i j : Nat) : Trip := smul k (mul (pw twoX i) (pw twoT j))',
'def zero : Trip := (0,0,0)']
names = []
for r, P in sorted(rows.items()):
    D = reduce(s.ilcm, [s.Rational(c).q for c in P.coeffs()], 1)
    terms = [(int(s.Rational(c) * D * 2**(3 - i - j)), i, j) for (i, j), c in P.terms()]
    body = ' (' * 0
    expr = 'zero'
    for k, i, j in terms:
        expr = f'add ({expr}) (term ({k}) {i} {j})'
    out.append(f'-- row {r}: {P.as_expr()}   (scale 8*{D})')
    out.append(f'def row{r} : Trip := {expr}')
    names.append(f'row{r}')
out.append('theorem all_rows_vanish : ' + ' ∧ '.join(f'{n} = zero' for n in names) + ' := by decide')
out += ['-- identities used on the slice: (2X)(2T) = -18, (2T)^2 = 6(2X), i.e. XT = -9/2 and T^2 = 3X',
'theorem slice_identities : mul twoX twoT = (-18,0,0) ∧ mul twoT twoT = smul 6 twoX := by decide',
'-- one-loop coefficients for remaining pairs (l,q,r) in SU(3)^3 with three families',
'def bC (q r : Int) : Int := -9 + 9 + 3*q + 3*r',
'def bL (l q : Int) : Int := -9 + 9 + 3*l + 3*q',
'def bR (l r : Int) : Int := -9 + 9 + 3*l + 3*r',
'theorem b_322 : (bC 2 2, bL 3 2, bR 3 2) = (12, 15, 15) := by decide',
'theorem balanced (l q r : Int) : bL l q = bR l r ↔ q = r := by unfold bL bR; omega',
'-- chi(cover) = -18, free Z3 quotient, three net families',
'theorem families : (-18 : Int) / 3 = -6 ∧ (6 : Int) / 2 = 3 := by decide',
'#print axioms all_rows_vanish', '#print axioms slice_identities', '#print axioms balanced', 'end AgentBReview']
open('AgentBReview.lean', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[-14:]))
