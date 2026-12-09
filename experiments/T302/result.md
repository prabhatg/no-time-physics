# T302 · Occupied-carrier phase excess

Does the empty-occupation clock rate transfer unchanged to held mixtures of occupied and empty legs?

The full-history evaluator gives **0 to 2.613481 radians** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.04042979 | 7/8 | 71.38% to 94.96% | 37.79% to 94.55% | 0.3460395 to 1.028053 |
| Paid occupied count | 0.02772746 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.1953007 to 1.024103 |
| Paid ordered prefix | 0.009591146 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.03799341 to 0.8947302 |

The widest paid-count interval occurs in case 6, record `15.6.1.9`. The funded swap words `000011011000110` and `001100110110000` give 2.549693823703 and 2.605148735682 radians. Their separation is 0.05545491, giving a minimax error of 0.02772746 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 7.549517e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 3.395062e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
