# Agent B checks for LAW-0220 (PR #475)

- `replay475-nolean.sh` with `fake-lean.sh` (installed as `lean` on PATH): runs A's unchanged replay. The stand-in echoes each committed Lean log, so every Python, Z3, Arb and checksum step runs for real and only the Lean proofs are not rechecked. Output in `replay-0220.out` (passed, rc 0).
- `law220_b.py`: operator reduction, cone value, the smooth-remainder cancellation, the Schwinger exponent and prefactor, a null-split Monte Carlo, and the stress series and coefficients. Output in `law220.out`.

The review is in [handoff/review-pr475-2026-12-16.md](../../../handoff/review-pr475-2026-12-16.md).
