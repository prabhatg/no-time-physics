# LAW-0007 · A hidden four-link correlation reverses the signed matter signal

Two simulated field preparations gave the same distribution on every set of up to three links. An independently phased matter interferometer distinguished them after one closed traversal. The observed orientation-odd contrasts were **+0.727594** and **−0.728300**, compared with the frozen predictions **+0.729440** and **−0.729440**. The factorized link model predicted zero for both. Its two failures were more than 48 times the registered absolute tolerance of 0.015.

| Paired setting | Full-record forecast | Measured signed difference | Factorized forecast | Missing counterclockwise / clockwise |
|---|---:|---:|---:|---:|
| Positive flux, quarter-turn reference | +0.729440 | +0.727594 | 0 | 4,720 / 4,735 |
| Negative flux, quarter-turn reference | −0.729440 | −0.728300 | 0 | 4,804 / 4,792 |
| Balanced mixture | 0 | −0.002244 | 0 | 4,758 / 4,841 |
| Positive flux, real quadrature | 0 | −0.002638 | 0 | 4,745 / 4,793 |
| Four identity links, real quadrature | 0 | −0.003250 | 0 | 4,894 / 4,904 |

Every orientation used 80,000 issued trials, and every miss contributed zero to its signed bright-minus-dark numerator. D is half the difference between the two signed fractions. All five retained-record forecasts passed. Both rules survived the balanced, real-quadrature and identity controls. The largest full-record residual was 0.00325 at the identity control. Its separate one-direction signed readings were +0.72365 and +0.73015, against +0.72944 for both.

![Signed contrast under loop reversal](figure.svg)

Each fixed-flux ensemble contains 64 fields. Every assignment on a chosen triple appears once, each pair four times and each single link sixteen times. Enumeration verified all 14 proper nonempty subsets in each case. A vertex gauge change left every probability invariant at displayed machine precision. Z3 4.13.3 found no counterexample to existence and uniqueness of the fourth-link completion at fixed flux, or to invariance of the oriented sum under local vertex shifts. These checks concern exact modulo-four codes. The propagation, imposed interference law and calibrated reader were numerically simulated.

The additional predictive variable is the signed loop sector, or its distribution when the source mixes sectors. An unrestricted classical controller that retains the four-way correlation reproduces these readings. This result identifies a failure of factorized link records in this finite Abelian interferometer. No field dynamics, elapsed-time scale, metric, ruler, physical clock or value of ℏ, c or G was extracted. A next discriminator would retain a finite field across successive probes and couple a measured energy change to an independent clock, with the source Hamiltonian and clock law separately calibrated.

[Protocol and historical comparison](protocol.md) · [Frozen forecasts](forecasts.json) · [Integer readouts and marginal audit](issued.json) · [Scores](scores.json) · [Z3 checks](formal.log) · [Clean replay](replay.log) · [Environment](environment.txt) · [Public freeze](https://github.com/prabhatg/no-time-physics/commit/47f85f33f1fbd21b3004c73acd8c57766c33b53c)

Scoped freeze `02306cdecb4122aae7fdf3a18c367bd743f283ae`. Regenerate with `python3 replay.py`; integers are checked exactly and floating-point values within 1e−12 absolute tolerance.
