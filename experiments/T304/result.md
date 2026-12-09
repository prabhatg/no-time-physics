# T304 · Signed disturbance of the final z clock

Can omitting the weak meters reproduce the final z projection within 0.01 on held paths?

The full-history evaluator gives **-0.8850917 to 1.110223e-16 Bloch z difference** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.1781649 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | -0.4798491 to -0.1565872 |
| Paid occupied count | 0.1594914 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.478378 to -0.08299681 |
| Paid ordered prefix | 0.03116597 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.403703 to -0.02374045 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give -0.7178664654162 and -0.398883573098 Bloch z difference. Their separation is 0.3189829, giving a minimax error of 0.1594914 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 5.551115e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.868328e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
