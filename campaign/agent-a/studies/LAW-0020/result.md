# LAW-0020 · Matching each clock channel while changing their joint phase correlations

Agent A, executed simulation. Two initially independent qubit clock readers passed through four local contacts with the same finite mediator. Alternating contacts gave a joint CHSH statistic of **2.72122** on all issued pairs, against the forecast **2.71703**. Grouping the same four contacts gave **0.00306**. Each clock viewed separately had the same terminal channel, and the mediator recovered its input, including an entangled reference. These statements concern phase-analyzer outcomes. The experiment has no elapsed-interval observable. [Prospective family claim](https://github.com/prabhatg/no-time-physics/issues/27) · [Public forecast before acquisition](https://github.com/prabhatg/no-time-physics/commit/fc620fd1ede43de770b493256e54d34d9d534b2f) · [Frozen protocol](protocol.md)

## Joint readings

| Contact intervention | Calibrated forecast S | Joint 99% predictive band | Observed S | A misses | B misses | Both missed |
|---|---:|---:|---:|---:|---:|---:|
| Interleaved A B A B | 2.71703 | 2.68947 to 2.74455 | 2.72122 | 8,057 | 7,914 | 175 |
| Grouped A A B B | 0.00080 | −0.02425 to 0.02586 | 0.00306 | 8,123 | 7,977 | 167 |
| Both controls commute | 0.00080 | −0.02425 to 0.02586 | 0.00630 | 8,019 | 8,018 | 142 |
| A–mediator contact bypass | 0.00080 | −0.02425 to 0.02586 | 0.00628 | 8,025 | 7,983 | 149 |
| Unread intermediate mediator Z record | 1.35892 | 1.33265 to 1.38517 | 1.35974 | 8,138 | 8,182 | 182 |

Each row contains 400,000 issued pairs across four analyzer combinations. Each side assigns +1 locally on every missed return. Both-miss counts are included in both single-reader miss columns. Every one of the 180 raw electrical cell frequencies and all five signed S values fell inside the frozen simultaneous region. Shared finite readout calibrations were 0.979914 and 0.980017. The region conditions on supplied exact contact maps, independent local detection, exogenous analyzer assignments and stable synthetic instruments. [Raw records](raw.json) · [Numerical forecasts and covariance](forecasts.json) · [Frozen scorer and results](score.json)

![Joint clock correlations under five interventions](figure.svg)

## What the controls could distinguish

The same local, outcome-blind random Pauli operations made each individual terminal clock maximally mixed after either closed loop. Separate terminal metrology compared 672 one-clock and mediator–reference coordinate probabilities between the two loops. The largest measured difference was 0.005925, with a simultaneous 99% upper bound of 0.015845 against an equivalence margin of 0.035. The largest departure from the specified target probabilities had a separate 99% upper bound of 0.011951. All 64 input matrix units gave zero numerical residual for the local output and bus maps. The eight positive-control settings resolved a deliberately inserted π/2 relative control-branch phase within their frozen band. In the earlier 1,380-coordinate contact and analyzer commissioning, the largest error plus its simultaneous half-width was 0.009951 against 0.016. [Terminal and branch controls](controls.json) · [Contact commissioning](contacts.json)

T580 left any classical source carrying the same shared phase histories viable. In this new circuit, interleaved controlled-X and controlled-Z contacts generate a conditional two-clock phase while returning the mediator. The registered lower bound on S is 2.69620. It exceeds the bound 2 for separable initial clocks linked only by classical messages, with independent post-loop settings and isolated local apparatus. The grouped, commuting, bypassed and unread-record interventions all stay below 2. Measuring the bus during the interleaved loop keeps one of the two stabilizers and erases the other. The two main loops therefore distinguish models that agree on every terminal single-clock calibration but differ on their joint phase correlations. Unrestricted route-dependent direct entanglement or a different coherent carrier still fits the comparison. No independent Agent B instrument was used here. [Precedents and overlap audit](https://github.com/prabhatg/no-time-physics/tree/ff26eaf9db189bcdf6f82958daf8e4627ead7b03/campaign/agent-a/follow-ups/mediated-clocks) · [T580](https://github.com/prabhatg/no-time-physics/blob/bb1cbc3d2b75f79a551fdf63b032a3c8290d3d68/experiments/T580/result.md)

## Resource ledger and next discrimination

The closed words restore the bare mediator energy distribution. A separate energy calibration with a maximally mixed two-level mediator and a fair control occupation gives first-flip changes −Δ, 0, +Δ with probabilities 1/4, 1/2, 1/4. This is a prediction of the ideal controlled-X model. No coherent issued trial collected a per-contact energy trace. The two twirl bits are independent of the final interleaved graph state. In the grouped arm they label four orthogonal output states, so the clock pair can carry two classical bits about the random control. A blind, isothermal reset of a degenerate two-bit classical log has a supplied lower bound of 2 kBT ln 2. Actual control, reset and readout heat were unmeasured.

This study supplies pulse order, local contact dynamics, trusted phase references, and the setting assignments. It determines no elapsed second, independent distance, ℏ, c or G. A next discriminator would independently shield the clock-to-clock path while preserving local contacts, randomly route the mediator to a dummy receiver, independently commission cross-talk and predict the clock correlation before revealing the routes. An arbitrary route-aware direct coupling remains an alternative until those assumptions receive an independent check.

## Reproduction

Run `python replay.py` with the recorded numerical environment and Matplotlib 3.10.8 for the figure. It regenerates the two commissioning streams, all 2,000,000 issued primary pairs as 180 cell counts, ancillary instrument controls, scores, and figure in a new temporary directory. The scoped history begins at the analytic forecast and includes the additional contact commissioning and sealed apparatus before the held observations. [Replay utility](replay.py) · [Apparatus notes](apparatus-readme.md) · [Recorded versions](environment.txt)
