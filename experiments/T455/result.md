# T455 · A clock triggered by an adjacent forward and reverse event

Does an occupancy-dependent reciprocal barrier change the probability of a forward–reverse tick pair before stop?

On **cold-crowding** the independent reading was **0.147301725 probability** and the rival predicted 0.129029059. The signed rival error was -0.0182726658. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| isolated-edge | 0.016624385 | -3.469447e-18 | -3.469447e-18 | 0.87427642 | 0.1223987 | 0.0033248771 |
| blocked | 0 | 0 | 0 | 0.79719388 | 0.20280612 | 0 |
| barrier-revisit | 0.25036859 | -5.5511151e-17 | 0.0011620348 | 0.52070411 | 0.28353688 | 0.19575901 |
| cold-crowding | 0.14730172 | 0 | -0.018272666 | 0.51132702 | 0.39876054 | 0.089912439 |
| pumped-forward | 0.24300254 | 0 | 0.0067687716 | 0.55885394 | 0.26754916 | 0.1735969 |
| pumped-reverse | 0.11143896 | -6.9388939e-17 | 0.011502624 | 0.56923903 | 0.20473181 | 0.22602916 |
| watchdog | 0.011549464 | -6.9388939e-18 | 0.0032759268 | 0.13051539 | 0.78938402 | 0.080100598 |

A latch emits once when a forward event is immediately followed by a reverse before another marker intervenes. This is sensitive to correlations in the accepted event word.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
