# T314 · Mean work supplied in the closed gap cycle

Can count-equivalent cycles end with different mean work?

The full-history evaluator gives **0 to 0.5712312 energy** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.05349371 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.08459889 to 0.2295307 |
| Paid occupied count | 0.04582186 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.04108979 to 0.2286785 |
| Paid ordered prefix | 0.0130733 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.01337775 to 0.1901589 |

The widest paid-count interval occurs in case 4, record `13.2.1.9`. The funded swap words `0001010000000` and `0000000010100` give 0.3201638680839 and 0.4118075868423 energy. Their separation is 0.09164372, giving a minimax error of 0.04582186 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 3.330669e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.973799e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
