# G376 · Irreversible entropy produced over a route

Can the count-only record predict entropy production, including the final population entropy?

The full-history evaluator gives **0 to 0.6620398 nats** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.04184987 | 7/8 | 71.38% to 94.96% | 58.38% to 94.55% | 0.09823286 to 0.2664674 |
| Paid occupied count | 0.02165914 | 6/8 | 46.92% to 94.55% | 46.92% to 94.55% | 0.04866437 to 0.2627507 |
| Paid ordered prefix | 0.001190805 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.01659067 to 0.2185048 |

The widest paid-count interval occurs in case 6, record `15.2.1.7`. The funded swap words `000010010000000` and `000000100100000` give 0.4896600022532 and 0.5329782874555 nats. Their separation is 0.04331829, giving a minimax error of 0.02165914 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 3.330669e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.825307e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
