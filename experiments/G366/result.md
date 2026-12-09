# G366 · Bright record and terminal +x click

Can a reader predict a terminal click jointly with a successful bright string before conditioning?

The full-history evaluator gives **0.0005340403 to 0.2346953 joint probability** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.01793672 | 3/8 | 71.38% to 94.96% | 71.38% to 93.57% | 0.03989535 to 0.1592382 |
| Paid occupied count | 0.01644393 | 1/8 | 46.92% to 94.55% | 46.92% to 94.55% | 0.03909347 to 0.1592148 |
| Paid ordered prefix | 2.542884e-05 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.03663958 to 0.1579604 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give 0.01076340500131 and 0.04365127089338 joint probability. Their separation is 0.03288787, giving a minimax error of 0.01644393 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 4.163336e-17. The largest discrepancy between a frozen issued forecast and its scored signal is 4.141132e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
