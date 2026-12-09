# G360 · Loaded clamp-to-mark distance

Does a paid record predict equilibrium ruler length to 0.01 when material is redistributed?

The full-history evaluator gives **1.463 to 7.305 length** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.123 | 8/8 | 71.38% to 94.96% | 38.22% to 88.74% | 2.215876 to 4.582173 |
| Paid occupied count | 0.082 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 1.875324 to 4.582173 |
| Paid ordered prefix | 7.993606e-15 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.9764137 to 4.290447 |

The widest paid-count interval occurs in case 6, record `15.2.1.7`. The funded swap words `000000100100000` and `000010010000000` give 6.422 and 6.586 length. Their separation is 0.164, giving a minimax error of 0.082 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 7.993606e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.516387e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
