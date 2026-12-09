# G371 · Real fundamental loop quadrature

Can the recorded contacts recover the real part of the endpoint loop expectation?

The full-history evaluator gives **-0.05907025 to 0.3351685 normalized trace** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.1590707 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.05046194 to 0.182523 |
| Paid occupied count | 0.07853847 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.04743893 to 0.182523 |
| Paid ordered prefix | 0.01710528 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.01361903 to 0.182523 |

The widest paid-count interval occurs in case 6, record `15.4.1.8`. The funded swap words `000011010100000` and `001100000010100` give 0.1157897846093 and 0.2728667337928 normalized trace. Their separation is 0.1570769, giving a minimax error of 0.07853847 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.665335e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 3.082257e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
