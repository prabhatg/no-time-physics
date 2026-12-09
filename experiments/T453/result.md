# T453 · Hot-mode clicks against a separate reversible gate clock

Can a one-collision calibration predict hot-mode clock ticks before a separate reference has toggled its registered count?

On **hot-launch** the independent reading was **1.06577346 mean forward clicks** and the rival predicted 2.42312348. The signed rival error was +1.35735003. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| blocked-vacuum | 0 | 0 | 0 | 0.88495575 | 0.11504425 | 0 |
| one-mode | 0.13217575 | 0 | 0.0031056333 | 0.88975151 | 0.10677018 | 0.0034783093 |
| hot-launch | 1.0657735 | 0 | 1.35735 | 0.4868774 | 0.11118188 | 0.40194072 |
| half-filled | 0.52739442 | -1.110223e-16 | 0.80868126 | 0.24918059 | 0.27990398 | 0.47091543 |
| cold-launch | 0.25542478 | -5.5511151e-17 | -0.25542478 | 0.49053275 | 0.22128886 | 0.2881784 |
| asymmetric-store | 0.45432759 | 5.5511151e-17 | 0.40923074 | 0.22237917 | 0.25147164 | 0.52614919 |
| short-ledger | 0.13859386 | 0 | -0.079605357 | 0.17759181 | 0.14806751 | 0.67434068 |

The bleaching counter detects H de-excitation. The two-state reference flips symmetrically at its calibrated rate. Counts are evaluated on successful returns with zero contribution from incomplete observations.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
