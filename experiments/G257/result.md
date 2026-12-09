# G257 · Heat and work in the separately powered backup

The spring and charge meter account for both backup work and bath energy. All 192 individual readings are certified within 0.01 energy unit. The benchmark can constrain these bounded energy stores even when the local records admit a long interval of clock exposure. Omitting the backup dissipation misses interval containment for all 192 readings and gives 168 midpoint errors above 0.01.

| Model | Covered | Certified | False certificates | Midpoint within 0.01 | Maximum half-width |
|---|---:|---:|---:|---:|---:|
| backup_spring | 192/192 | 192 | 0 | 192 | 0.002930243 |
| omit_drive | 0/192 | 192 | 168 | 24 | 0.002848846 |

A certificate promises absolute error ≤0.01 for the midpoint over the allowed range. A wide interval can cover the measurement while offering little predictive precision. All trial counts refer to a deterministic simulation grid. See the [frozen protocol](protocol.md) for the local observables, assumptions and blind scoring. [Scores](scores.csv) · [Committed intervals](predictions.csv) · [Numerical refinement](summary.csv)
