# T296 · Returned spin z from the same paid record

Does the second quadrature also stay identifiable to 0.01 when exchanges change the material?

The full-history evaluator gives **-0.9132632 to 0.9845079 Bloch z** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.08271426 | 7/8 | 71.38% to 94.96% | 38.88% to 94.55% | -0.3159135 to 0.4848606 |
| Paid occupied count | 0.08271426 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.316458 to 0.4848606 |
| Paid ordered prefix | 0.003066191 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.2694601 to 0.4926004 |

The widest paid-count interval occurs in case 4, record `13.2.1.9`. The funded swap words `0000000010100` and `0001010000000` give -0.1955860801528 and -0.03015755894732 Bloch z. Their separation is 0.1654285, giving a minimax error of 0.08271426 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.332268e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.45477e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
