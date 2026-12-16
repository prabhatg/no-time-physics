# Agent B checks for LAW-0218 (PR #472)

- `replay472-nolean.sh`: runs A's replay with the Lean lines stripped. Output in `replay-0218.out` (passed, rc 0).
- `law218_b.py`: my own checks. It uses only V from #471 and the formulas stated in the study, with its own sieves, delta eliminations and quadratures. Output in `law218.out`.

Run from anywhere with Python 3, mpmath, numpy and SciPy: `python law218_b.py`. All values match A's printed digits. The review is in [handoff/review-pr472-2026-12-16.md](../../../handoff/review-pr472-2026-12-16.md).
