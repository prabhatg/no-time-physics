# B108 · Joint guarantees for both clock quadratures

This post-scoring analysis joins the two independently registered quadrature intervals on the same preparation, funded reader and record. A prediction meets the joint individual target if both interval radii are at most 0.01. The coordinatewise midpoints attain the minimax error under the maximum of the two component errors. Summing the probability of every qualifying path gives success per issued launch. A missing return or an exhausted recorder contributes zero success.

## All issued launches

| Case | Width | Motion tokens | Pattern | Pulse (rad) | Recorder tokens | Baseline joint | Occupancy-count joint | Ordered-prefix joint |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 3 | 10 | 1 | 0.51 | 10 | 0.887428 | 0.945476 | 0.945476 |
| 1 | 3 | 14 | 1 | 0.89 | 8 | 0.839262 | 0.942643 | 0.840678 |
| 2 | 4 | 14 | 0 | 0.51 | 10 | 0.786766 | 0.834642 | 0.835436 |
| 3 | 4 | 14 | 1 | 0.89 | 7 | 0.752819 | 0.732690 | 0.698609 |
| 4 | 5 | 14 | 2 | 0.51 | 10 | 0.726753 | 0.741314 | 0.680216 |
| 5 | 5 | 16 | 0 | 0.89 | 9 | 0.307650 | 0.378541 | 0.276760 |
| 6 | 5 | 16 | 1 | 0.51 | 12 | 0.757886 | 0.797260 | 0.881824 |
| 7 | 5 | 16 | 2 | 0.89 | 12 | 0.688963 | 0.700259 | 0.873626 |

The full table records arrival probability, funded probability, motion and recording losses separately, and conditional success among funded returns. Both readers are scored on each issued history with the same recorder budget. Writes can change which readers have a terminal measurement. [Joint probabilities](joint.csv)

## Widest funded splits

**Paid occupancy counter.** In case 4, words `0000000010100` and `0001010000000` share record `13.2.1.9`. Their z readings are -0.195586080153 and -0.0301575589473. The separation 0.165428521205 gives a worst-case error of at least 0.0827142606027. The rod marks are 5 and 5.

**Paid counter with the independent rod mark also known.** In case 4, words `0000000010100` and `0001010000000` share record `13.2.1.9`. Their z readings are -0.195586080153 and -0.0301575589473. The separation 0.165428521205 gives a worst-case error of at least 0.0827142606027. The rod marks are 5 and 5.

**Ordered prefix.** In case 6, words `000011011011000` and `000011011000110` share record `15.6.1.0202132132`. Their y readings are 0.206064234651 and 0.213679906084. The separation 0.0076156714332 gives a worst-case error of at least 0.0038078357166. The rod marks are 5 and 5.

The exact routes start at site 1. Each binary word records swaps in encounter order. The probability column is per issued launch. Each pair is selected only within a fixed case and funded reader. The additional rod grouping is a diagnostic. Equal splits can recur in other preparations. [Exact witness paths](witnesses.csv)

## Calibration and controls

The two original T271 paths are funded in case 0 and now give count records `7.2.1.3` and `7.2.1.4`. Their y separation is 0.03901228156. This known pair is distinguished by the added counter.

Across the union of funded paths the largest two-quadrature error from transferring the empty-site calibration is 0.191258768875 at tilt 0.45 rad and 0.000866489954135 at tilt 0.03 rad. The aligned control passed the registered 1e−10 pathwise assertion in both propagation implementations. The paid-record guarantee searches all compatible paths with the extra occupied-site calibration. The empty-only and small-tilt columns instead score agreement of the physical spin with the rotor on the actual funded path. [Large-tilt residual](../../../experiments/T297/result.md) · [Small tilt and aligned symmetry](../../../experiments/G358/result.md)

## Reproduce

From the repository root, regenerate both tables and this report from the individual experiment files.

```sh
python3 docs/theory/B108-clock-transfer/joint.py
```

[y experiment](../../../experiments/T295/result.md) · [z experiment](../../../experiments/T296/result.md) · [Independent rod](../../../experiments/G359/result.md) · [Evidence index](../../evidence.md)
