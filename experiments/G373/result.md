# G373 · Forward-minus-reversed profile appearance

Can reversal change e-to-mu appearance although the occupied-contact count is fixed?

The full-history evaluator gives **-0.4068597 to 0.259087 probability difference** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.2564226 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | -0.01428609 to 0.009491742 |
| Paid occupied count | 0.1538908 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.006141037 to 0.009491742 |
| Paid ordered prefix | 0.02613549 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.001871797 to 0.009491742 |

The widest paid-count interval occurs in case 6, record `15.6.1.9`. The funded swap words `001100110001100` and `001100110110000` give -0.3576915976408 and -0.04990996344093 probability difference. Their separation is 0.3077816, giving a minimax error of 0.1538908 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 4.218847e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 2.952499e-15. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
