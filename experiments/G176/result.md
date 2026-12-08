# G176 · Work stored in the unfinished pointer survives until reset

On the ochre encounter detector, the pointer made 6.642099 advances and 2.712971 retreats per launch. Its net draw of 3.929128 pointer-gap units appeared as heat at reset. Counting four units only on the .969157 completed reads gave 3.876627, missing .052501 units per launch left in unfinished pointers. A .25-unit latch released additional heat. The short-only renewal forecast missed total cycle work by .013065 and reset heat by .011837, both beyond the .01-unit criterion.

| Fixture and reader | External detector drive | Recharge cells | Total cycle work | Reset heat | Missed launches per launch | Missed home entries per launch |
|---|---:|---:|---:|---:|---:|---:|
| Copper encounter | .485009 | 3.966185 | 4.451194 | 4.216185 | .790223 | 4.035623 |
| Copper independent | .477598 | 3.966185 | 4.443783 | 4.216185 | .751825 | 4.044102 |
| Ochre encounter | .481162 | 3.929128 | 4.410290 | 4.179128 | .793652 | 3.998483 |
| Ochre independent | .460482 | 3.929128 | 4.389610 | 4.179128 | .678412 | 4.155576 |

Positive work denotes energy supplied. Initial pointer/latch states recur after reset and recharge. The total cycle expenditure includes recharge once. The .096916 read drive and .134247 capture drive for ochre encounter dissipate at readout. The reset heat listed above separately accounts for the pointer and latch. The full signed row-by-row balance matched within 1e−10 on every specimen. Copper’s forecast matched both energy observables, whereas ochre’s independent forecast missed total cycle work by .023267.

A missed launch is a launch that reached home before the stopping record and never registered there. The entry measure separately counts home reentries, giving more than one miss per launch. With an independent witness, the counter can stop before the test carrier ever enters the home region. The bookkeeping assumes specified cell gaps, latch and pulse work, immediate thermal relaxation and ideal restoration. It excludes the work of the two clocks, the route, the auxiliary witness and long-term storage of the readout. No thermodynamic temperature or fundamental erasure cost was inferred.

[Protocol](protocol.md) · [Energy and misses](contrasts.csv) · [Half-slot ledgers](measurements.csv.gz) · [Frozen predicted ledgers](forecast.csv.gz) · [Figure](figure.svg) · [Replay](README.md)
