# T178 · Which part of a blocked return can local pickup records identify?

Once the home carrier delivered its local record, the oriented-quadrant filter reconstructed **all 1,320 eligible individual clock readings** within 0.01 across two routes and three materials. Its largest error was 0.002244. This filter saw opaque specimen IDs, local reference/rod readings, signed contact impulses and the carrier at the detector. It received no elapsed-time column, hidden latch preparation, physical clock reading or scoring weight.

| Installed gate | Recorded reference data | Failed channels out of 1,320 | Worst error |
|---|---|---:|---:|
| Intermittent | Endpoints and quadrant crossings | 0 | 0.002244 |
| Intermittent | Endpoints only | 622 | 1.992080 |
| Clear | Endpoints and quadrant crossings | 0 | 0.002244 |
| Clear | Endpoints only | 0 | 0.002244 |

Each of 132 eligible pairs of held preparations had the same complete sequence of wrapped endpoint angles, piston displacements, contact tags, admission order and signed impulses. The paired launches differed in whether the far latch held the piston while the oscillator completed an additional turn. The largest resulting difference between true rotor phasors was **1.832918**. For the transverse spin it was **1.992185**. Every pair had a difference greater than 0.02 in at least one tested component. By the triangle inequality, one point estimate based only on those endpoints cannot be within 0.01 of both true readings.

The dense record resolves these particular histories by counting the oscillator's intervening quadrant crossings. If a full turn’s crossings are missing, the ambiguity returns even with exact endpoint positions. The pre-launch ensemble and the post-exposure individual reconstruction answer different questions, with different denominators.

## Calibration and scope

The pre-launch predictor uses five independent local Bernoulli calibrations with 524288 attempts each. Their single-rate standard errors range from 0.000542 to 0.000689. The reference angular endpoints have 4096 counts per turn and the displacement pickup has 25000 counts per rod. The oriented reconstruction assumes monotone reference advance and bounded turns per segment. Field axes, prepared mass ratios, pulse couplings, known topology, energy and rod standards are supplied. No elapsed seconds enter the reconstruction. A common rescaling of dynamical durations with compensating inverse frequency scales leaves angular records invariant. Held scores measure synthetic ensemble and instrument transfer, without an independent laboratory validation.

[Protocol](protocol.md) · [All pre-launch scores](scores.csv) · [Conditional scores](conditional-scores.csv) · [Figure](figure.svg)
