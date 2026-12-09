# G568 · Pair-preparation memory in a terminal ruler

Can preparations with identical single-site occupancies return a different independent loaded span?

On **strong-filter** the independent reading was **0.825941255 mark units** and the rival predicted 0.590199542. The signed rival error was -0.235741713. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| uniform-source | 0.90449549 | 0 | 0 | 0.2348278 | 0.37357366 | 0.39159854 |
| known-pinned | 1.1939613 | 0 | 0 | 0.31423589 | 0.37397881 | 0.31178529 |
| adjacent-pair | 1.3578055 | -2.220446e-16 | -0.19076727 | 0.3462649 | 0.35901183 | 0.29472327 |
| alternating-pair | 1.1493411 | 0 | 0.017697205 | 0.28760994 | 0.30179709 | 0.41059297 |
| outer-pair | 0.99396821 | 0 | 0.17307006 | 0.24711442 | 0.32177454 | 0.43111104 |
| reverse-word | 0.72792742 | 2.220446e-16 | -0.018923787 | 0.24143087 | 0.47990933 | 0.27865979 |
| strong-filter | 0.82594125 | 1.110223e-16 | -0.23574171 | 0.19447198 | 0.22534722 | 0.58018081 |

A separate ruler reads the sum of three loaded local bonds after forward and reverse heat events. No clock phase enters its calibration.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
