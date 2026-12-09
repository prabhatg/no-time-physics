# G365 · Probability of a complete bright meter record

Does the retained contact record determine the probability that every weak meter gave +1?

The full-history evaluator gives **0.0005717538 to 0.7310041 probability** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.04501765 | 7/8 | 71.38% to 94.96% | 71.38% to 88.74% | 0.05546741 to 0.4709827 |
| Paid occupied count | 0.03374821 | 5/8 | 46.92% to 94.55% | 46.92% to 94.55% | 0.05438336 to 0.4709526 |
| Paid ordered prefix | 0.0001984362 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.05050091 to 0.4692263 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give 0.01192418760412 and 0.07942060158024 probability. Their separation is 0.06749641, giving a minimax error of 0.03374821 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.110223e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.27991e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
