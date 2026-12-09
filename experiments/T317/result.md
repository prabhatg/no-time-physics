# T317 · Proper echo delay on the shell interior clock

Can the return record resolve the two-way proper echo after both optical delay and home clock redshift?

The full-history evaluator gives **0.6323855 to 9.428461 geometric time** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.2894547 | 8/8 | 71.38% to 94.96% | 37.68% to 88.74% | 1.928493 to 4.12058 |
| Paid occupied count | 0.2875149 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 1.201622 to 4.10524 |
| Paid ordered prefix | 0.006272686 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.6197108 to 3.761562 |

The widest paid-count interval occurs in case 6, record `15.2.1.7`. The funded swap words `000010010000000` and `000000100100000` give 8.785572582021 and 9.360602423854 geometric time. Their separation is 0.5750298, giving a minimax error of 0.2875149 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 2.842171e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 4.756195e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
