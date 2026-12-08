# G197 · Can a return clock recover the separation measured by material bonds?

A separately excited wave of reversible rod contacts reached the target in exactly two placements on plain amber and three on plain violet. Gating one additional bond on a strong home recoil changed the distance while leaving the carrier's return, pad and clock records identical. The fitted gated prediction transferred to all four detector/route combinations with maximum mean-placement error 0.004523. A prediction based on plain-ring counts fails on the gated worlds.

| Route and stop | Gate-open probability | Plain placements | Gated mean placements | Absolute gated-model error |
|---|---:|---:|---:|---:|
| Amber encounter | 0.569068 | 2 | 1.430932 | 0.002207 |
| Amber independent | 0.533841 | 2 | 1.466159 | 0.001892 |
| Violet encounter | 0.538929 | 3 | 1.922142 | 0.004523 |
| Violet independent | 0.490954 | 3 | 2.018092 | 0.003834 |

All means include stopped blanks and timeouts with their original-launch weights. The local probe floods neighboring contacts from home until the target first responds. Rod-bonds and rod-sweeps preserve the separate graph and first-hit records. An individual first arrival is an integer. The fractional values arise from the mixture of open and closed fixtures at stop.

The return records and one-cell calibration admit both bond mechanisms. A physical rod sweep or independent information about the brace distinguishes them. Multiplying every admitted link's physical length by the same positive factor also preserves both instruments' dimensionless records. The doubled values in range.csv illustrate the unresolved metric scale. No absolute distance in metres or conversion into clock cycles follows from this experiment.

## Calibration and limits

The ground truth enumerates weighted finite paths through 12 receipts. It is exact for this truncated synthetic apparatus up to binary64 arithmetic and decimal serialization. Each fitted rate used 131072 independent short counts. The following binomial standard errors describe the calibration, with no held-out refit. swap 0.608101 ± 0.001348, advance0 0.667885 ± 0.001301, advance1 0.549652 ± 0.001374, eff 0.760422 ± 0.001179. Rest and unit-impulse quadratures were exact supplied local calibrations. The split points, topology, two material response laws, pointer energy gaps, maximum receipt count and launch preparations were specified before the held outputs. The results are conditional on those inputs. They supply neither physical link lengths nor a universal time rate. Additional random seeds, real detector noise and universality across real materials remain untested.

[Registered design](protocol.md) · [All scores](scores.csv) · [Range comparisons](range.csv) · [Raw rod bonds](rod-bonds.csv) · [Wavefront contacts](rod-sweeps.csv) · [Figure](figure.svg)
