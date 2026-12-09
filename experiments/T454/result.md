# T454 · Which clock gives the first indication?

Does the excitation click before the first reference toggle on a trajectory that later returns a complete record?

On **hot-launch** the independent reading was **0.402827656 probability** and the rival predicted 0.742355722. The signed rival error was +0.339528066. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| blocked-vacuum | 0 | 0 | 0 | 0.88495575 | 0.11504425 | 0 |
| one-mode | 0.13217575 | 0 | 0.0031056333 | 0.88975151 | 0.10677018 | 0.0034783093 |
| hot-launch | 0.40282766 | 5.5511151e-17 | 0.33952807 | 0.4868774 | 0.11118188 | 0.40194072 |
| half-filled | 0.15208293 | -8.3266727e-17 | 0.25683431 | 0.24918059 | 0.27990398 | 0.47091543 |
| cold-launch | 0.092887275 | -4.1633363e-17 | -0.092887275 | 0.49053275 | 0.22128886 | 0.2881784 |
| asymmetric-store | 0.12251065 | 4.1633363e-17 | 0.20499516 | 0.22237917 | 0.25147164 | 0.52614919 |
| short-ledger | 0.087726962 | 0 | -0.058232713 | 0.17759181 | 0.14806751 | 0.67434068 |

A coincidence latch registers the temporal ordering of the first forward transfer and first independent reference toggle. Equal final click counts do not identify this ordering.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
