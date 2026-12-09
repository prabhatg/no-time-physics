# G572 · Correlation of recovered heat-pointer parity with a terminal site

Does a terminal site retain information about parity beyond the separate site and parity averages?

On **echo-pointer** the independent reading was **-0.0988023302 covariance per issue** and the rival predicted -0.0562941703. The signed rival error was +0.0425081599. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| transparent-record | 0 | 0 | 0 | 0.31423589 | 0.37397881 | 0.31178529 |
| single-hop | 0 | 0 | 0 | 0.78600262 | 0.21399738 | 0 |
| echo-pointer | -0.09880233 | -4.1633363e-17 | 0.04250816 | 0.3462649 | 0.35901183 | 0.29472327 |
| twisted-record | 0.051535935 | -1.3877788e-17 | -0.02221836 | 0.21387324 | 0.43588403 | 0.35024274 |
| reverse-pointer | -0.043555637 | -2.7755576e-17 | 0.019606288 | 0.2383221 | 0.39860542 | 0.36307249 |
| biased-spins | -0.051238585 | -4.8572257e-17 | 0.032959358 | 0.35485399 | 0.34686623 | 0.29827978 |
| three-hit | -0.042707998 | -6.9388939e-18 | 0.026700596 | 0.15237883 | 0.41064856 | 0.43697261 |

Given a complete return compute Cov(pointer parity, terminal site occupancy) and multiply by its return probability. Both signs and nulls are retained.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
