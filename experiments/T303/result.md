# T303 · Clock polarization after unselected weak readings

Can the paid receiver predict the final ensemble x projection after both kinds of meter were applied?

The full-history evaluator gives **-0.5232271 to 0.2835801 Bloch x** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.1581895 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | -0.3702316 to -0.1051895 |
| Paid occupied count | 0.09976037 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.3717399 to -0.1269345 |
| Paid ordered prefix | 0.04663976 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.3753777 to -0.1159933 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give -0.1633386340253 and 0.03618211506196 Bloch x. Their separation is 0.1995207, giving a minimax error of 0.09976037 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 3.469447e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.993228e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
