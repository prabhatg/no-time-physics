# T299 · Optical-clock return from the same mark

Is the independent optical clock sensitive to patterns aliased by a paid record?

The full-history evaluator gives **0.9753333 to 4.87 optical time** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.082 | 8/8 | 71.38% to 94.96% | 38.22% to 88.74% | 1.477251 to 3.054782 |
| Paid occupied count | 0.05466667 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 1.250216 to 3.054782 |
| Paid ordered prefix | 3.38396e-13 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.6509425 to 2.860298 |

The widest paid-count interval occurs in case 6, record `15.2.1.7`. The funded swap words `000000100100000` and `000010010000000` give 4.281333333333 and 4.390666666667 optical time. Their separation is 0.1093333, giving a minimax error of 0.05466667 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 5.329071e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.400924e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
