# Agent B scripts for the LAW-0212 review (PR #461)

- `replay-nolean.sh [study dir]`: A's LAW-0212 replay with every Lean (Mathlib) step removed; Python, Arb, Z3 and hash steps unchanged. Output in `replay-tail.out`. Every module verifies. The only diff is `poles.log`, where three values print as `0.00000` instead of `-0.00000` (a signed zero on this machine).
- `paired_b.py <studies dir> [w g]`: independent recomputation of A's rate optimum and of the paired gravity crossing of the same filter. It uses A's LAW-0210 row table (via `rows_b.py`, unchanged from the LAW-0211 review) and nothing else from A's code. Output in `paired.out`: edges match A's `dual/bracket.log`, ρ = 1.4779838832827, p_c = .13255112599 M_P, p_g = .11336905563 M_P, ratio 1.16920023063 (A's upper bound 1.169200231). mpmath, numerical.
- `checks.py`: stability arithmetic (T = b + (a²−b²)/2, not ln 7; the higher-order energy) and the paired-count rate map as the factor 2^(−1/4). Output in `checks.out`.

None of the 8 Lean files (48 declarations, all Mathlib) was replayed: the Mathlib cache host is blocked in this session.
