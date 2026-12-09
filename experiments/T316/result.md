# T316 · Clock-frequency shift across the shell

Can the reader recover the internal-to-external frequency ratio when the shell radius changes?

The full-history evaluator gives **-0.06735726 to -0.04165203 fractional frequency** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.007957292 | 0/8 | 71.38% to 94.96% | 71.38% to 94.96% | -0.06017754 to -0.03639413 |
| Paid occupied count | 0.006225873 | 0/8 | 46.92% to 94.55% | 46.92% to 94.55% | -0.05981629 to -0.0244307 |
| Paid ordered prefix | 0.0003620621 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.05708592 to -0.01496505 |

The widest paid-count interval occurs in case 2, record `13.2.1.7`. The funded swap words `0000010010000` and `0001001000000` give -0.06190784561332 and -0.04945609935912 fractional frequency. Their separation is 0.01245175, giving a minimax error of 0.006225873 for this record. Its half-span remains within the registered 0.01 tolerance.

The largest full-history discrepancy between the two numerical evaluations is 0. The largest discrepancy between a frozen issued forecast and its scored signal is 4.836409e-15. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
