# T408 · A silent contact clock with persistent pinning

Can consecutive contacts with no registered switch distinguish specimen-fixed mobility from a newly drawn mobility at each contact?

The largest signed separation occurred for **thermal-jitter**. The instrument gave **0.262940782 probability**. The frozen candidate gave 0.262940782 and the rival gave 0.127880964. The rival signed residual was -0.135059817 probability.

The candidate missed its 1e-07 numerical tolerance in 0 of 7 issued preparations. The rival exceeded the separate 0.0001 probability discrimination threshold in 5 of 5 held-out preparations.

| Preparation | Candidate | Measurement | Signed error | Rival error | Logger exhausted |
|---|---:|---:|---:|---:|---:|
| no-contact | 1 | 1 | -3.33066907e-16 | 0 | 0 |
| single-contact | 0.760574638 | 0.760574638 | 0 | -2.22044605e-16 | 0 |
| repeat-one | 0.405402248 | 0.405402248 | -5.55111512e-17 | -0.090648626 | 0.37424123 |
| three-pulse | 0.527203509 | 0.527203509 | -1.11022302e-16 | -0.0594833321 | 0.290931684 |
| neighbor-revisit | 0.414027618 | 0.414027618 | -5.55111512e-17 | -0.0840178086 | 0.39538395 |
| tension-hold | 0.309404133 | 0.309404133 | -2.22044605e-16 | -0.122606593 | 0.444573888 |
| thermal-jitter | 0.262940782 | 0.262940782 | -1.11022302e-16 | -0.135059817 | 0.503595628 |

All sums use issued probability mass one for each preparation. Terminal physical readings are accessible through a dedicated channel. The finite contact ledger reports its own exhaustion probability, including all exhausted histories. The table contains exact synthetic ensemble means and numerical roundoff. There is no sampling error estimate or comparison with measured matter.

The instrument counts whether any domain switched during the entire contact word. A silent clock includes every issued history with zero switches.

[Frozen protocol](protocol.md) · [Numeric forecasts](forecasts.json) · [Measured path totals](measurements.json) · [Signed errors](scores.csv) · [Figure](figure.svg)
