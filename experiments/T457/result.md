# T457 · A silent recoil clock at finite bias

How often can the gate finish its word with no recoil at all despite active modes and an equilibrium-compatible barrier?

On **cold-crowding** the independent reading was **0.102337464 probability** and the rival predicted 0.0184473823. The signed rival error was -0.0838900816. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 3/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| isolated-edge | 0.74626866 | 0 | 0 | 0.87427642 | 0.1223987 | 0.0033248771 |
| blocked | 0.79719388 | 0 | 0 | 0.79719388 | 0.20280612 | 0 |
| barrier-revisit | 0.034645456 | 0 | 0 | 0.52070411 | 0.28353688 | 0.19575901 |
| cold-crowding | 0.10233746 | 0 | -0.083890082 | 0.51132702 | 0.39876054 | 0.089912439 |
| pumped-forward | 0.018240851 | 0 | 0 | 0.55885394 | 0.26754916 | 0.1735969 |
| pumped-reverse | 0.1231277 | -8.3266727e-17 | -0.0071725073 | 0.56923903 | 0.20473181 | 0.22602916 |
| watchdog | 0.046318245 | -2.7755576e-17 | -0.02690584 | 0.13051539 | 0.78938402 | 0.080100598 |

The gate certificate requires the full reference word, while the recoil detector must stay quiet on every preceding interval.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
