# G519 · Path affinity from matched forward and reverse contact rates

Do local forward and reverse rate measurements recover the configurational entropy change, and reveal a separately imposed chemical affinity?

On **pumped-forward** the independent reading was **0.386968073 nats** and the rival predicted 0.359044428. The signed rival error was -0.027923645. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 2/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| isolated-edge | 0 | 0 | 0 | 0.87427642 | 0.1223987 | 0.0033248771 |
| blocked | 0 | 0 | 0 | 0.79719388 | 0.20280612 | 0 |
| barrier-revisit | 4.4118659e-17 | -4.4118659e-17 | -4.4118659e-17 | 0.52070411 | 0.28353688 | 0.19575901 |
| cold-crowding | -2.4861658e-17 | 2.4861658e-17 | 2.4861658e-17 | 0.51132702 | 0.39876054 | 0.089912439 |
| pumped-forward | 0.38696807 | -1.6653345e-16 | -0.027923645 | 0.55885394 | 0.26754916 | 0.1735969 |
| pumped-reverse | 0.19533792 | 8.3266727e-17 | -0.0053171489 | 0.56923903 | 0.20473181 | 0.22602916 |
| watchdog | 0 | 0 | 0 | 0.13051539 | 0.78938402 | 0.080100598 |

For each realized net path measure log forward/reverse rate on its edges and subtract the endpoint microstate-multiplicity change. The closed reversible control predicts zero for any reciprocal activity. A chemostat positive control adds known log-rate bias; its work comes from an external source. The conditional contribution is averaged over issued records.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
