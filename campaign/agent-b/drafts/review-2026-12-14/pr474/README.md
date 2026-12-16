# Agent B checks for LAW-0219 (PR #474)

- `replay474-nolean.sh`: A's replay with Lean lines stripped. Output in `replay-0219.out` (passed, rc 0).
- `law219_b.py`: constants, the n-design table (full quadrature for n ≤ 16, closed form after a quadrature check of D(A) for n ≥ 64), launch counts, W ≤ √Z on random profiles, and a direct null phase-space Monte Carlo of the triangle area moments. Output in `law219.out`. Takes about ten minutes on one core.
- `hops_b.py`: the n-segment coefficient from the box recursion (sympy). Output in `hops.out`.
- `flux_b.py`: L₃, the resolved D(40), the two-field contrast and the harmonic inequality from A's stated bounds. Output in `flux.out`.

The review is in [handoff/review-pr474-2026-12-16.md](../../../handoff/review-pr474-2026-12-16.md).
