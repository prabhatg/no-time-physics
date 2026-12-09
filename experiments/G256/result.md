# G256 · A separate length measurement on two fixtures

A correctly surveyed mount and the backup meter give valid intervals for all 96 held rod lengths and certify 64 within 0.01 rod pitch. Assuming the shorter mount on both fixtures covers 48/96 and yields 32 falsely confident midpoint predictions. This is a transfer between two calibrated spatial readings; a clock reading alone cannot identify which mount was installed.

| Model | Covered | Certified | False certificates | Midpoint within 0.01 | Maximum half-width |
|---|---:|---:|---:|---:|---:|
| backup | 96/96 | 64 | 0 | 64 | 0.2847457 |
| fixed_mount | 48/96 | 64 | 32 | 32 | 0.2847457 |

A certificate promises absolute error ≤0.01 for the midpoint over the allowed range. A wide interval can cover the measurement while offering little predictive precision. All trial counts refer to a deterministic simulation grid. See the [frozen protocol](protocol.md) for the local observables, assumptions and blind scoring. [Scores](scores.csv) · [Committed intervals](predictions.csv) · [Numerical refinement](summary.csv)
