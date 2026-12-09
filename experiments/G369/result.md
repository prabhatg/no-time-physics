# G369 · Voltage on the remote electrode

Can a reader at return predict an independently placed far-electrode pickup?

The full-history evaluator gives **-1.500493 to 1.083355 voltage** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.7302157 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | -0.2401861 to 0.08564669 |
| Paid occupied count | 0.7302157 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.2401861 to 0.08564669 |
| Paid ordered prefix | 0.06371799 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.2401861 to 0.08564669 |

The widest paid-count interval occurs in case 1, record `11.3.0.5`. The funded swap words `00001001100` and `00110010000` give -0.6788553223018 and 0.7815761227467 voltage. Their separation is 1.460431, giving a minimax error of 0.7302157 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 6.661338e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 1.659783e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
