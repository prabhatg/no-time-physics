# Adversarial record and verification

A mathematical reviewer and a physical reviewer independently received the proposed return rule, the observation boundary and the finite-energy challenge. They developed counterexamples and subsequently reviewed the code and results. This is internal AI review with shared project context. Some findings were discussed before the [freeze](protocol.md), including proposed words, exact count bounds, a spectral interval and initial quantum predictions. No external replication or blind observations.

| Challenge | Disposition |
|---|---|
| Mean convergence alone guarantees the finite forecast | Rejected by [arbitrarily long prefixes](slow.csv). Capacity, constant supply and exact exchange produce the finite interval. |
| A stationary path should allow perfect next-event forecasting | Rejected at a particular 64-label history in an ergodic 144-cycle. The global accuracy of a model-aware classifier is much better. [Every phase](histories.csv) |
| The prediction secretly uses a clock | Partly confirmed. The rule counts acknowledgments and the model has a period-eight factor. No physical duration is read. The origin of regular supply is open. |
| A changing feed leaves the forecast intact | False. Feed four instead of five permits exactly 32 highs in 64. A constant integer supply is a substantive prior. |
| A one-bit meter makes individual labels unnecessary | Only for the block inventory count with trusted feed, counter, two endpoint readings and no extra reservoir. It cannot certify propagation or all winners. |
| Quantum mean conservation suffices | Rejected. The independent coin covers only about 30.11% of the predicted interval trials and needs additional hidden work storage. [Quantum analysis](quantum.md) |
| Silence can be removed by conditioning on recorded events | Rejected. Loss can reverse the observed majority. A trapped branch can make verification vanishingly rare. |
| A matching stress average identifies the law | Rejected by two [matched contacts](transfer.csv), including one preserving both conditional means. |
| A point probe always gives a fixed response | Narrowed. The exact table uses a specified gap and detour. The full uncertainty envelope is retained. |
| A masked bulk coupling is a stable rival | Unestablished. Negative differential response remains in the table alongside a weaker version. |

The sharp all-N variance bound, finite-history filter, bare-unitary restriction, hidden-contact transfer tests and bias sweep are exploratory. The frozen scores and limitations are retained. The strongest remaining attack is a hidden store supplying a compensating transfer with an unrecorded clock or preparation phase. A first test would close the feed and measure exchanges at both ends, then vary its correlations at fixed total work.

## Reproduce

[Design commit](https://github.com/prabhatg/no-time-physics/commit/9928ad34c59b003eee4e9b8fe5dea5f4e69166be) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

Extract the replay archive and run the following in LAW-0132 with the pinned Python, Lean and Z3 executables on PATH.

~~~bash
bash verify.sh
~~~

The wrapper checks the archive payload, copies only inputs into a new directory, checks the frozen protocol, reruns the calculations and compares hashes. Byte identity depends on libraries and fonts. All small numerical identities use absolute error below 1e−9. Graph, stock and conditional record checks use integers and rationals. There is no sampling seed.

| Artifact | Verification |
|---|---|
| [Observer](observer.py) · [Returns](returns.py) · [log](returns.log) | Accessible rule, all phases of two cycles, every initial stock and seven feeds at selected horizons, dynamic paths through 128 and exact graph powers through one trillion, resource accounting |
| [Spectrum](spectrum.py) · [log](spectrum.log) | 24 edges, 37 simple cycles, 256 residue choices, 115 feasible stock intervals, Fourier checks on cycles up to 32,784 positions |
| [Quantum](quantum.py) · [log](quantum.log) | Integer branch weights through 128, independent exact dual effects through 64, phase, stationary measure, trap and mean-only controls |
| [Transfer](transfer.py) · [log](transfer.log) | Reversal, conditional responses, two bias attacks, off-guide determinant, derivatives and sharp variance examples |
| [Balance.lean](Balance.lean) · [axioms](Balance.log) | 17 Lean statements including arbitrary legal paths, telescoping, calibration, future coverage, endpoint recovery, minimax lower bounds and reversal |
| [Phase.lean](Phase.lean) · [axioms](Phase.log) | 16 Lean statements including residue transitions, paired layer restriction, gap inequality under its hypotheses, finite-chain summation, clipping and pressure budgets |
| [Solver](solver.py) · [models](solver.log) · [SMT-LIB](queries.smt2) · [standalone](standalone.log) | 66 queries with 58 exclusions and eight satisfiable witnesses. This includes individual checks of the 24 supplied edge inequalities, graph feasibility, discrete phase and real-valued controls. |

Lean Std verifies the stated discrete lemmas. The gap formalization takes the bounded-run implications as hypotheses. The continuous Hilbert-space, spectral and PDE arguments, realization of an instrument and stationarity are not formalized end to end. Z3 repeats the algebraic encodings independently of Lean. Its graph check receives the edge table and potential drops from the exact enumeration. Initial Lean cast syntax and linter issues were corrected before replay. No admitted proof, unknown solver result or timeout remains.
