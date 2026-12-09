# G570 · Parity of the heat pointer after transfer reversal

Can retained coherent storage be distinguished from parity of separately written pointer bits?

On **biased-spins** the independent reading was **0.296566956 parity per issue** and the rival predicted 0.0763690203. The signed rival error was -0.220197936. The candidate passed 7/7 issued configurations within 1e-08. The rival exceeded the discrimination threshold in 5/5 held-out configurations.

| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |
|---|---:|---:|---:|---:|---:|---:|
| transparent-record | 0.31423589 | 5.5511151e-17 | 5.5511151e-17 | 0.31423589 | 0.37397881 | 0.31178529 |
| single-hop | -0.045706839 | 0 | 0 | 0.78600262 | 0.21399738 | 0 |
| echo-pointer | 0.1465425 | -5.5511151e-17 | -0.052000068 | 0.3462649 | 0.35901183 | 0.29472327 |
| twisted-record | 0.14566199 | -2.7755576e-17 | -0.063416826 | 0.21387324 | 0.43588403 | 0.35024274 |
| reverse-pointer | 0.18658458 | -2.7755576e-17 | -0.072889171 | 0.2383221 | 0.39860542 | 0.36307249 |
| biased-spins | 0.29656696 | 1.6653345e-16 | -0.22019794 | 0.35485399 | 0.34686623 | 0.29827978 |
| three-hit | 0.080489552 | 0 | -0.048666788 | 0.15237883 | 0.41064856 | 0.43697261 |

One-contact calibration is identical for a reused qubit and a fresh qubit per center transfer. Read final Z of the retained qubit or parity of all independently written bits under the rival.

All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.

[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)
