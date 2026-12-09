# T297 · Two-quadrature error of the empty-only calibration

Does the rotor alone predict both spin components within 0.01 on every funded history at tilt 0.45?

The full-history evaluator gives **1.110223e-16 to 0.1912588 quadrature error** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.05227427 | 7/8 | 71.38% to 94.96% | 37.68% to 94.55% | 0.02436036 to 0.1039455 |
| Paid occupied count | 0.0488044 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.01945008 to 0.1038349 |
| Paid ordered prefix | 0.003807836 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.006679829 to 0.09659754 |

The widest paid-count interval occurs in case 4, record `13.2.1.9`. The funded swap words `0000000010100` and `0001010000000` give 0.03390986379916 and 0.1315186574064 quadrature error. Their separation is 0.09760879, giving a minimax error of 0.0488044 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.332268e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 3.31124e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
