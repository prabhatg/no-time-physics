# How to reproduce LAW-0111

Extract the replay ZIP and run **bash verify.sh** from LAW-0111. See [environment.txt](environment.txt). The script checks all hashes, copies inputs to an empty directory, recreates the data and proof logs and compares every byte. Allow several minutes. Different BLAS, solver or font versions can change hashes. For a cross-platform comparison use 10⁻⁵ absolute tolerance for correlation scores, 10⁻⁶ for orbital leakage, 10⁻⁷ for the same-grid intervals, and exact solver outcomes. The original design thresholds are separate.

## Evidence order

Each design was saved before its own scores. Follow-ups use earlier outcomes. The repository history records these stages.

| Design | Public commit |
|---|---|
| [Material and resonant readout](protocol.md) | [b408fcc](https://github.com/prabhatg/no-time-physics/commit/b408fccc9809ed1ff027409b7310bc00309e1cb4) |
| [Unfiltered pulse](pulse.md) | [93b59d4](https://github.com/prabhatg/no-time-physics/commit/93b59d46cccff5606b63748c167638a902cdc8c4) |
| [Smooth pulse](envelope.md) | [091f90d](https://github.com/prabhatg/no-time-physics/commit/091f90d2963aa675643d8b990c011e4dbe5e5902) |
| [Metric timing](lapse.md) | [5cc77aa](https://github.com/prabhatg/no-time-physics/commit/5cc77aa3cd282ad664da2de8bdc15557c2413344) |
| [Control and phase challenge](validation.md) | [c6c9975](https://github.com/prabhatg/no-time-physics/commit/c6c997582344aa2139c1a49e07d93b1957c5e0fb) |

## Calculation map

- field.py, mobile.py and gravity.py are unmodified LAW-0110 inputs. Their old main programs are unused. strip.py writes rails.csv with controls, low and high energies, bias and bridge, orbital gap, overlaps and signed preparation work. Use 193 and mode both for the primary pair. The calibration specimen has uniform rails. Bias holds the original bridge.
- model.py writes measure.csv, line.csv and blocks.csv. X and Z are the exchange-only analyzers. Perfect sets the orbital transition magnitude to unity while retaining ladder edges and trigger errors. The common projection includes free label phases as explained in [mechanism.md](mechanism.md). PhaseMin and phaseMax give four times the kernel coefficient before applying polarities, even for fixed forces. Variance is the interaction contribution. The cold 512 grid is the primary case. The 256–1024 score spread is .000268 and the last change is .000048. The corresponding final common-return change is .000013. These estimates concern the resonant calculation.
- pulse.py reconstructs the cold density including cross-sector phases and writes pulse.csv. Filtered 1 provides a direct matrix check of resonant exchange. Dephased 1 intentionally removes coherence between distinct joint numbers. Envelope and window programs write like-named tables. Use dephased 0 throughout the primary readout. Square rows use 16 bands per rail. At durations .1, 4 and 128, 32 bands change S by less than 10⁻⁹. At equal 5.2, 8 and 16 bands give the same smooth score within 10⁻¹⁰. Window rows at eight bands compare 128 and 256 slices. The correct timing changes S by .00000313 and worst loss by less than 1.2×10⁻⁸. These are convergence observations. They do not bound all numerical errors.
- controls.py independently builds the cold input for each force law. controls.csv uses 128 slices, filtered 0 for the final full readout, filtered 1 for the exterior check. Numeric rule names are signed ladder phase advances at B. A phase advance rotates the state oppositely to the axis convention in measure.csv. Erased dephases the ladders. Correlations are expectations with no Monte Carlo noise. The same calibration, preparations and discretizations are shared, so rows are correlated.
- flips.py writes flips.csv. With zero transverse term the vacuum amplitude discrepancy falls from .004393 to 6.36×10⁻⁹. The finest two flip probabilities differ by less than 5×10⁻¹² for the fixed bridge. radial.py writes radial.csv with the source-free differences and evolving mass. The 512 to 1024 change in the directional interval difference is .00000998. Energy drift remains below 10⁻¹⁰.
- audit.py checks scores, solver examples, refinements and error budgets. plot.py uses transition ceilings at orbital overlap one, controls.csv full readout, window.csv coherent 256-slice rows and radial.csv at 1024. Open [audit.log](audit.log) for quantitative bounds.
- The first prediction of sufficient single-port readout was a design objective expected to fail. The extra-port success, quick square failures, smooth 5.2 leakage failure, changed schedule and signed phase failure must be considered together. No external peer replication has taken place.

## Proof scope

[Readout.lean](Readout.lean) uses Std with scaled integers and natural counts. See [axiom report](lean.log). Reflection checks the mirrored potentials, railSum the real rotation identity, transverse and measured the strength ceiling, contrast and onePort the scalar CHSH implication conditional on the operator estimate. Paid and phaseCommon cover energy labels for arbitrary functions of the totals. Detuning, work, recordError and travel give elementary excitation, energy, prediction and timing implications. The norm estimate, spectral pairing, thermal trace, quantum dynamics, gravity, continuum limit and numerical results are outside that kernel proof.

[Z3 queries](checks.smt2) use exact real polynomial arithmetic under a ten-second per-query timeout. The [log](solver.log) has six exclusions and three satisfiable examples. Checks 2 and 3 assume the operator inequality, with s an upper bound at both sites. The witnesses are a uniform strip with cosine .6 and sine .8, a zero-bridge strip with unit X transition, and a 1.01 versus 1 gap mismatch. The audit checks the first two with direct strip diagonalization and replays the third as a level difference. The final two exclusions use rounded inputs checked against the simulations. Neither solver verified a claim about nature.
