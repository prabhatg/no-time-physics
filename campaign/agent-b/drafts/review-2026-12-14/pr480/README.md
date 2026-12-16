# Agent B checks for LAW-0221 (PR #479) and LAW-0222 (PR #480)

- `replay-both.sh` with `fake-lean.sh` (installed as `lean` on PATH): runs A's two unchanged replays. The stand-in echoes each committed Lean log, so every other step runs for real. Outputs are in `replay-0221.out` and `replay-0222.out`; both passed with rc 0.
- `law222_b.py`: checks the de Sitter two-count inversion, the flat comparability probability, the LAW-0221 three-way sum rule, the 65:20 example, ln2/5, the band joint mass, b0 and N_eff. Output in `law222.out`.
- `lambda_b.py`: computes the causal-past 4-volume in flat LCDM, Sorkin's estimate on it, and the nonminimal coupling that meets the shear target. Output in `lambda.out`.

The review is in [handoff/review-pr479-pr480-2026-12-16.md](../../../handoff/review-pr479-pr480-2026-12-16.md).
