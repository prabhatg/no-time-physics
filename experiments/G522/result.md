# G522 · Mechanical memory of incomplete telemetry

How much unsigned net recoil remains on trials without a complete timing record?

On **cold-recoil** the independent reading was **0.585003252 momentum units** and the rival predicted 0.41147325. The signed rival error was -0.173530002. The candidate passed 8/8 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| empty-reserve | 0 | 0 | 0 | 0 | 0 | 1 |
| single-unwritten | 0.11419862 | -4.1633363e-17 | -4.1633363e-17 | 0.8175145 | 0.11808543 | 0.06440007 |
| shared-debit | 0.57002387 | 0 | -0.063301665 | 0.076372295 | 0.28601972 | 0.63760798 |
| separate-debit | 0.25873135 | -1.6653345e-16 | -0.041855767 | 0.34557824 | 0.34034756 | 0.3140742 |
| high-charge | 0.56990589 | 1.110223e-16 | -0.089843048 | 0.1840976 | 0.36097825 | 0.45492415 |
| starved | 0.45686521 | -1.6653345e-16 | -0.027053722 | 0.024784157 | 0.30831744 | 0.66689841 |
| cold-recoil | 0.58500325 | 0 | -0.17353 | 0.32819587 | 0.3087527 | 0.36305143 |
| double-all-rates | 0.57002387 | 0 | -0.063301665 | 0.076372295 | 0.28601972 | 0.63760798 |

A separately powered terminal momentum latch reads the recoil store, including cases that exhaust the main record or miss return. The score is |net impulse| on those cases and zero on successful cases.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
