# G157 · Can flight range be transferred between two baselines?

The distance increased from 12 to 18 supplied lattice units. Using only conversion-tagged home clicks, the predicted difference from mean flight time was 6.92613. The discrepancy +0.92613 failed the registered 0.5-unit tolerance.

| Baseline | Tagged home probability per launch | Tagged mean return time | All-home mean time |
|---:|---:|---:|---:|
| 12 | 0.081730 | 14.80840 | 14.21551 |
| 18 | 0.079581 | 21.73453 | 20.55897 |

The analyzer froze the speed at the launch mode's free group velocity, two sites per generator time unit. A constant latency should cancel upon differencing the two inferred round trips. Adding three time units to both records did cancel; adding another two only to the longer route shifted the inferred difference by two sites. The calibrated speed and common latency therefore do not suffice for the selected, finite-window ensemble. The packet has nonzero spectral width, conversion changes the outgoing kinetic distribution, and detection depends on the arriving mode. These data alone do not apportion the residual among those effects.

Using all home clicks gave a difference of 6.34347 and met the numerical tolerance, while admitting direct launch background. Comparing the tagged result to that inclusive result prevents an apparent range success from being mistaken for calibration transfer on collision-confirmed routes. Lengths and a clock for the detector bins were specified independently.

## Preparation and scope

The generator supplies a finite lattice, hopping constants, open boundaries, a local two-channel interaction, a fixed home and bypass apparatus, a clock-rate ratio of 0.8 on the carrier and half-unit interrogation bins. A carrier pulse launches from the same five-site pad that reads its reverse mode. The free home and traveler clocks keep running, including during contact. The finite support moves in a seven-site well. A home capture is the first accepted detection at that pad during the forty-unit observation window. A converted home capture also certifies an earlier internal exchange. All results are numerical.

[Frozen protocol](protocol.md) · [Simulated measurements](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
