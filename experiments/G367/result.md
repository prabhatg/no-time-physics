# G367 · Correlation of first and last weak readings

Does the record determine the signed endpoint correlation after all interior meter outcomes are summed?

The full-history evaluator gives **-0.1446279 to 1 signed correlation** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.1684374 | 8/8 | 71.38% to 94.96% | 30.88% to 88.74% | 0.08936831 to 0.6294519 |
| Paid occupied count | 0.1401898 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.06049482 to 0.6291334 |
| Paid ordered prefix | 0.04621428 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.03463977 to 0.6252206 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give -0.1123382982018 and 0.1680413775243 signed correlation. Their separation is 0.2803797, giving a minimax error of 0.1401898 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.94289e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 5.000167e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
