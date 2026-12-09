# T456 · Physical waiting interval to termination at a kinetic barrier

Can a reversible activity barrier alter the mean waiting interval to return, watchdog decay or recorder exhaustion while preserving the equilibrium law?

On **cold-crowding** the independent reading was **3.06738875 rate-time units** and the rival predicted 2.14753506. The signed rival error was -0.919853685. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| isolated-edge | 0.87427642 | -1.110223e-16 | -1.110223e-16 | 0.87427642 | 0.1223987 | 0.0033248771 |
| blocked | 1.690051 | 0 | 0 | 0.79719388 | 0.20280612 | 0 |
| barrier-revisit | 2.577608 | 1.7763568e-15 | -0.052995683 | 0.52070411 | 0.28353688 | 0.19575901 |
| cold-crowding | 3.0673887 | 8.8817842e-16 | -0.91985368 | 0.51132702 | 0.39876054 | 0.089912439 |
| pumped-forward | 2.6754916 | 1.3322676e-15 | -0.097286252 | 0.55885394 | 0.26754916 | 0.1735969 |
| pumped-reverse | 1.7060984 | -2.220446e-16 | -0.025859762 | 0.56923903 | 0.20473181 | 0.22602916 |
| watchdog | 1.9253269 | 4.4408921e-16 | -0.30549066 | 0.13051539 | 0.78938402 | 0.080100598 |

An absolute reference stopwatch reads the full residence interval to every absorbing class. The supplied continuous-time rate scale is necessary for this observable.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
