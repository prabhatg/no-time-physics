# T313 · Excitation probability of the returned thermometer

Does occupation count alone predict the population after finite relaxation?

The full-history evaluator gives **0.1078085 to 0.3143199 probability** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.06409313 | 8/8 | 71.38% to 94.96% | 30.88% to 88.74% | 0.1377093 to 0.2637475 |
| Paid occupied count | 0.04785397 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.1005 to 0.2624481 |
| Paid ordered prefix | 0.02050533 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.06270584 to 0.2428099 |

The widest paid-count interval occurs in case 6, record `13.4.1.7`. The funded swap words `0000110000110` and `0011001100000` give 0.142062051861 and 0.2377699962828 probability. Their separation is 0.09570794, giving a minimax error of 0.04785397 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.110223e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.690692e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
