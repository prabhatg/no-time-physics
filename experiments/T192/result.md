# T192 · Charge and winding after primary depletion

The backup certifies both clocks on all 48 settings that finish before its charge is exhausted. It certifies neither clock on the other 48 settings. All 192 measured increments remain inside their intervals. A stopped primary by itself certifies none.

| Model | Covered | Certified | False certificates | Midpoint within 0.01 | Maximum half-width |
|---|---:|---:|---:|---:|---:|
| backup | 192/192 | 96 | 0 | 96 | 5.030786 |
| primary_stopped | 192/192 | 0 | 0 | 0 | 5.608333 |

A certificate promises absolute error ≤0.01 for the midpoint over the allowed range. A wide interval can cover the measurement while offering little predictive precision. All trial counts refer to a deterministic simulation grid. See the [frozen protocol](protocol.md) for the local observables, assumptions and blind scoring. [Scores](scores.csv) · [Committed intervals](predictions.csv) · [Numerical refinement](summary.csv)
