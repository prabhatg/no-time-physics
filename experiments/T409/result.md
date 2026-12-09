# T409 · Ramsey phase with fixed or renewed kinetic disorder

Does a phase-sensitive gap analyzer resolve specimen-fixed mobility when both mobility laws agree on one contact?

The largest signed separation occurred for **neighbor-revisit**. The instrument gave **0.13588957 contrast**. The frozen candidate gave 0.13588957 and the rival gave 0.15087291. The rival signed residual was 0.0149833405 contrast.

The candidate missed its 1e-07 numerical tolerance in 0 of 7 issued preparations. The rival exceeded the separate 0.0001 contrast discrimination threshold in 5 of 5 held-out preparations.

| Preparation | Candidate | Measurement | Signed error | Rival error | Logger exhausted |
|---|---:|---:|---:|---:|---:|
| no-contact | 1 | 1 | -3.33066907e-16 | 0 | 0 |
| single-contact | 0.475347744 | 0.475347744 | 0 | -5.55111512e-17 | 0 |
| repeat-one | 0.130000645 | 0.130000645 | 2.77555756e-17 | -0.00741894709 | 0.37424123 |
| three-pulse | 0.365668516 | 0.365668516 | -3.88578059e-16 | 0.0017291754 | 0.290931684 |
| neighbor-revisit | 0.13588957 | 0.13588957 | -1.94289029e-16 | 0.0149833405 | 0.39538395 |
| tension-hold | 0.0524566611 | 0.0524566611 | -2.63677968e-16 | -0.00281092579 | 0.444573888 |
| thermal-jitter | 0.00838036448 | 0.00838036448 | 5.72458747e-17 | 0.00425891721 | 0.503595628 |

All sums use issued probability mass one for each preparation. Terminal physical readings are accessible through a dedicated channel. The finite contact ledger reports its own exhaustion probability, including all exhausted histories. The table contains exact synthetic ensemble means and numerical roundoff. There is no sampling error estimate or comparison with measured matter.

The terminal analyzer returns cos(2πΣ A). It retains hidden mobility information only through the sampled state history, with the usual phase aliasing.

[Frozen protocol](protocol.md) · [Numeric forecasts](forecasts.json) · [Measured path totals](measurements.json) · [Signed errors](scores.csv) · [Figure](figure.svg)
