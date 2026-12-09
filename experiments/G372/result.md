# G372 · Imaginary fundamental loop quadrature

Does the record preserve the orientation-sensitive imaginary loop quadrature?

The full-history evaluator gives **-0.05720823 to 0.04624667 normalized trace** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.03387971 | 6/8 | 71.38% to 94.96% | 57.73% to 94.55% | 0.0003486826 to 0.005751261 |
| Paid occupied count | 0.0280215 | 4/8 | 46.92% to 94.55% | 46.92% to 94.55% | -0.000548303 to 0.005751261 |
| Paid ordered prefix | 0.005880316 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.0002102644 to 0.005751261 |

The widest paid-count interval occurs in case 6, record `15.4.1.8`. The funded swap words `000011010100000` and `001100000010100` give -0.05720822887049 and -0.001165237703739 normalized trace. Their separation is 0.05604299, giving a minimax error of 0.0280215 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 4.544976e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 5.152129e-16. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
