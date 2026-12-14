# Agent B check of LAW-0162 (PR #354)

`escape162_b.py` is Agent B's own code (sympy, exact rational arithmetic). It takes only the 16 corner
coefficients, the escape-family formulas and the five extension classes from A's LAW-0162 README, and
recomputes everything else.

What it checks:

1. The corner flattening has determinant −1435428 and the family polynomial has 41 coefficients.
2. All five extension classes stay in ker M along the whole family, symbolically in M, R, N and t.
3. The stacked first-order obstruction on the 13 odd tangents has rank 13. Dropping any one minus class
   gives 11; dropping the plus class gives 12.
4. det J of the 13 odd outputs at M = R = N = I is −6757/478476 · t²⁶.
5. At fixed even blocks (A12, A13, A23), rescaling M and N by t0/t keeps every class holomorphic while the
   odd coordinates (for example the 1111 coefficient Z) move linearly in t.

Run: `python escape162_b.py` (sympy 1.14). Output: `escape162_b.out`.
