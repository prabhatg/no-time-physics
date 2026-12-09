# T311 · Electron-to-tau appearance on the same specimen

Does the same record suffice for the held-out tau analyzer?

The full-history evaluator gives **6.801737e-05 to 0.7794077 probability** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.2193345 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.08931616 to 0.3729681 |
| Paid occupied count | 0.1529156 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.06867859 to 0.3729681 |
| Paid ordered prefix | 0.05508318 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.05378144 to 0.3729681 |

The widest paid-count interval occurs in case 7, record `15.4.1.11`. The funded swap words `000101000001100` and `000001100010100` give 0.2572811454886 and 0.5631123135518 probability. Their separation is 0.3058312, giving a minimax error of 0.1529156 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 6.328271e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.946044e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
