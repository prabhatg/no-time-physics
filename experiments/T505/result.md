# T505 · Two-clock polarization difference at heat return

Are site marginals sufficient to transfer the difference of two X readouts after a directed heat return?

On **outer-pair** the independent reading was **0.0215526224 polarization** and the rival predicted 0.0330011777. The signed rival error was +0.0114485553. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| uniform-source | 0.099356984 | -1.3877788e-17 | -1.3877788e-17 | 0.2348278 | 0.37357366 | 0.39159854 |
| known-pinned | 0.23559136 | -2.7755576e-17 | -2.7755576e-17 | 0.31423589 | 0.37397881 | 0.31178529 |
| adjacent-pair | 0.039890357 | -6.9388939e-18 | -0.0068891794 | 0.3462649 | 0.35901183 | 0.29472327 |
| alternating-pair | 0.037560554 | 1.3877788e-17 | -0.0045593759 | 0.28760994 | 0.30179709 | 0.41059297 |
| outer-pair | 0.021552622 | -1.3877788e-17 | 0.011448555 | 0.24711442 | 0.32177454 | 0.43111104 |
| reverse-word | -0.024618918 | 3.1225023e-17 | -0.0095280623 | 0.24143087 | 0.47990933 | 0.27865979 |
| strong-filter | -0.004915781 | -3.1225023e-17 | 0.0013960505 | 0.19447198 | 0.22534722 | 0.58018081 |

Two separately coupled qubits are read in X on the same returned ensemble. The score is X_A minus X_B per issued preparation.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
