# LAW-0492 · Can conservation cap microscopic event rates?

| Sector | Change and test that could fail | Duration input | Length input |
|---|---|---|---|
| Gravity and relativity | Single-channel random recoil fails conditionally. Reverse the force response and vary source mass | Lab hold | Vertical weak field and lattice supplied |
| Vacuum and cosmology | No vacuum equation. Background illumination changes available power. Measure incoming and outgoing flux | External integration | Mode geometry supplied |
| Dark matter | No dark coupling derived. Compare a directed flux with opposing momentum currents and recoil heating | Exposure supplied | Source direction supplied |
| Clocks | A reference race gives relative counts. Change reference linewidth and count stopping | Counts, SI conversion supplied | No length in the race |
| Distance | Vary arm pitch to test the predicted quadratic loss floor at small phase | Fringe scan supplied | Lattice wavelength and site counts |
| QFT | A propagating field limits entropy per power. Open a second polarization at equal total power | Bandwidth supplied | Boundary modes supplied |
| Gauge and charge | Kicks preserve probe charge. Check for state changes and leaked optical channels | Detection window supplied | Mode and apparatus supplied |
| Particles and masses | At fixed acceleration and spacing the proposed lower envelope scales as mass to the 3/2 power. Compare species | Hold supplied | Shared baseline supplied |
| Quantum measurement | Conditional asymmetry restricts independent phase noise. Log all lost atoms and common phase | Readout supplied | Port geometry supplied |
| Statistical mechanics | Independent labels consume capacity. Measure conditional message rate and count correlations separately | Blocks or reference counts | Channel supplied |
| Strong and nuclear | No binding law derived. Compare isotope dependence with inertial mass including the mass defect | Common external hold | Lattice and isotope trapping shifts supplied |

**Answer.** Conservation by itself supplies no universal maximum number of microscopic interactions. It can cap changes that consume a minimum resource, carry a minimum directed impulse, or export independently recoverable information through a specified channel. A lower rate follows if the same random kicks must produce both a force phase and high interference visibility. The upper and lower bounds can cross.

**Tested hypothesis.** One independent Poisson stream delivers each atom's weight by elastic reflection, generates the relative phase, and exports one fresh fair bit per kick in one outgoing mode family. For suspended Cs-133 the upper limit is **2.589 billion/s**. With at least 90% of the usual gravitational phase, the 20 s Xu scan requires **at least 10.59 billion/s** under the equal-weight error model. The predicted contrast ceiling is $1.98\times10^{-9}$ against a refitted .0676. Panda's 70 s comparison is inconclusive at the chosen threshold. These are tests of a conjunction. No experiment here observes a gravitational information stream.

![Long-hold data and fits](fringes.svg)

**A second way to test it.** Rapid oscillations persisting late in a scan require a generator with a large derivative and small damping. A bounded Poisson rate limits every derivative. At 5 s the Xu scan requires at least 2.879 billion/s under the nominal equal-weight analysis, even without specifying how much of the gravitational phase the kicks generate. This exploratory result assumes that all fast hold-dependent phase comes from stationary marks, plus a smooth baseline. It survives both weightings within their noise assumptions. Cycle covariance and selection remain unresolved. [Analysis, input attribution, statistics and sensitivity](data.md).

**Decision.** Drop the strong one-bit Poisson law as a viable default for the specified interferometer. Retain the conditional inequality and the measurement strategy. Neither a discovery nor an empirical preference for emergent time, distance or a unified theory follows. [Derivation, escapes and next experiment](model.md) · [decision record](gate.md).

## What changed since LAW-0491

We checked [#1041](https://github.com/prabhatg/no-time-physics/pull/1041) and the newer branches before scoring. No Agent B review of LAW-0491 was present. The latest review located was [#1037 on LAW-0487](https://github.com/prabhatg/no-time-physics/pull/1037). Its distinction between accepted paths and all attempts is decisive here. The newer in-session audits below are separate from Agent B. We verified and replayed the prior archive's computational checks, reviewed the evidence index and followed the relevant branches of the argument.

* LAW-0240 and 0449 exposed hidden work reservoirs and binding-related loss. LAW-0462–0464 showed why an assigned recoil is insufficient to derive spin-two gravity. This study stays at the laboratory weak-field level.
* LAW-0485–0489 separated rotation, records, exchange order and the clock calibration. A conserved transfer alone does not specify its location in a history. LAW-0490 and 0491 showed how shared fluctuations and a timed realization can mimic the clock.
* The remaining obstruction was that a finite series of harmonic gains can be matched by raising a jump rate. We derived the **sharp** minimum complex error $2r/3$ at the frozen cap $2.5r$ for the third harmonic. For the given two calibrated harmonics this applies even to freely distributed positive phase advances with wraps. At $3r$ an explicit rival matches all three. A physical cap remains essential. The atom measurements are a separate one-coherence test.

## Prior art and scope of the contribution

The limits on [orthogonal evolution](https://arxiv.org/abs/quant-ph/9710043) and [entropy flow](https://doi.org/10.1088/0305-4470/16/10/012) are established physics. [Temporal Fisher information and speed limits, 2026](https://doi.org/10.1103/x95d-fhpq) concerns the information in changing distributions and dynamical costs. A bound on distinguishable change does not count every hidden mark. [Receiver limitations, 2026](https://arxiv.org/abs/2604.07087) caution against equating capacity with actual performance.

[Decoherence-free entropic gravity](https://arxiv.org/abs/2012.10626) already uses weak stochastic momentum translations to approach ordinary gravity. [Atom tests of pairwise classical channels](https://arxiv.org/abs/1612.07735), [decoherence versus diffusion](https://arxiv.org/abs/2203.01982) and [stochastic gravitational modes, 2026](https://arxiv.org/abs/2605.05375) constrain other mechanisms. Recent preprint leads on [apparatus recoil](https://arxiv.org/abs/2607.08819) and [mechanical oscillators](https://arxiv.org/abs/2611.17260) motivate instrument and heating controls. No numerical bound here relies on those two leads. The combination tested here adds the cost of readable labels on the force carrier, a scan-shape test and a sharp finite moment prediction. The moment argument uses standard positive Gram matrix methods. We make no priority claim.

## Challenge ledger

| Challenge | Disposition and evidence |
|---|---|
| A force fixes the phase | False without extra hypotheses. [Mathematical review](math-audit.md) gives exact wrap witnesses and proves the next-harmonic disk. [Replay](mathcheck.log) |
| Labels are free or unavoidable | Both universal claims fail. [Physical review](record-audit.md) derives the capacity, a tighter optional spectral constraint and a silent rival. [Replay](recordcheck.log) |
| A hidden periodic clock could suppress shot noise | Scope-limiting. [Random offset construction](model.md) gives revivals at the same mean force and activity. [Replay](score.log) |
| Fitted contrast is an unbiased Gaussian datum | Rejected. [Instrument review](optical-audit.md) initially used summaries. Its secondary 70 s number is superseded by the deposited data. [Summary calculations](opticalcheck.log) |
| Removing the 90% assumption is impossible | Conditional progress. [Independent regression review](raw-audit.md) and [replay](rawcheck.log) reproduce the derivative test and stress covariance. Post-score exploratory method |
| Isolated atoms, stationary hold, absence of feedback, fair sampling | Open. Record missing atoms and simultaneous reference phases. The 10 s weighting disagreement and 70 s non-rejection are retained |

Three reviewers received the decision record. The mathematics and channel reviews worked separately. The optical reviewer first assessed literature and summary numbers, then saw the new analysis codes and independently implemented the projections. The later implementation is a replication of shared methods. No further independent experiment is implied.

## Unification and emergence

The shared mathematical object is the marked translation law. It links mean momentum, matter-wave phase, decoherence and potential information flux. The intensity and impulse distribution remain free subject to the bounds. Channel count, label entropy and reflection geometry are imposed. Mass, local acceleration, $\hbar$, c, the Born readout, trap, laser phase, spacing and reference are supplied. The statistical fits estimate offsets, quadratures and a noise scale. No fundamental constant or interaction spectrum is derived.

**Time.** Dependency and relative counts can be specified first. A reference resource, boundary direction and supply of new records are still needed. The same records admit timed Poisson dynamics. Thermodynamic irreversibility of a reset supplies no universal microscopic tick.

**Distance.** An interferometer reads a phase, and independently calibrated lattice sites supply d. For example replacing d by twice d and each impulse by half its original value leaves every phase mark unchanged at the same count. An independent force reading breaks that particular ambiguity. A time-based mechanism with relational arm labels and a supplied metric description can both encode these data. There is no reconstruction of length here. A fundamental metric remains possible in **every row**. We assume a local weak field in 3+1 Lorentzian spacetime, convention $(-+++)$, a supported laboratory, oriented vertical and prepared boundary states. No dynamical geometry, universal source coupling, cosmological solution or nonlinear Einstein equation is obtained.

## Replay

Unzip the study, enter LAW-0492 and run **bash verify.sh --skip-lean** for the computational checks. The script checks SHA-256, eight exact logs and the SVG. Python 3.12.16 standard library, Linux libz3.so.4 (local Z3 4.13.3), bash and coreutils. No simulation seeds or network required. Use **python3 checks.py --queries** for the SMT input. [Z3 log](checks.log) has nine inconsistent systems and eight pinned witnesses over exact reals, including outward-rounded SI inequalities. The 5 s solver timeout yielded no unknowns. Arithmetic witnesses alone do not certify realizable apparatus.

For the full run put Lean 4.19.0 and Mathlib v4.19.0 on the Lean environment path and run **bash verify.sh**. [Lean workflow](https://github.com/prabhatg/no-time-physics/actions/runs/52757975197) checked [20 declarations](Work.lean), [axioms](Work.log), without sorry. The proofs cover algebraic implications, the disk and the cubic witness. The entropy integral, general moment sufficiency, statistical assumptions and data interpretation are external to Lean. Clean computational verification and Lean verification are separate. [Manifest](MANIFEST.sha256). [Review and continuation](../../LAW-0492-handoff.md) in the repository. Manuscript held.
