# LAW-0493 · Can interactions generate correlated histories without a pre-existing clock?

| Sector | Result or next falsifier | Duration input | Length input |
|---|---|---|---|
| Gravity and relativity | Paired recoil still loses too much Cs contrast. Reverse orientation and monitor the support | Lab gate or reference count | Weak vertical potential and arm spacing supplied |
| Vacuum and cosmology | No origin for fresh carriers. Test whether history correlations depend on orientation and epoch | Epoch supplied | Frame supplied |
| Dark matter | No coupling derived. Test burst statistics against a matched steady momentum flux | Exposure supplied | Detector geometry supplied |
| Clocks | Negative gap correlation follows from one stored choice. Thin reference records selectively | Relative contact order. Seconds require calibration | No length in local transition rule |
| Distance | Transfer fixed recoil across six separations. Check two independently calibrated lattices | Hold supplied | Optical wavelength and sites supplied |
| QFT | A bounded opportunity model smooths every count-driven observable. Test higher harmonics and coherent inter-contact drift | Activity supplied in laboratory tests | Mode boundary supplied |
| Gauge and charge | A donor can load one excitation, then discharge at either contact. Count every silent exchange and charge leak | Local order | Physical junction supplied |
| Particles and masses | Standard inertial mass fixes recoil. Compare isotopes at the same momentum budget | Hold supplied | Lattice scale supplied |
| Quantum measurement | Two-source sequences separate fresh choices from short replay. Reverse paths and monitor loss | Order alone for the proposed test | Collector and causal paths supplied |
| Statistical mechanics | Bounded relative diffusion requires a phase register in a finite irreducible Markov device. Measure slips after resets in a transport chain | Contact count | Sites supplied |
| Strong and nuclear | Weak mixing in a hadronic pair tests the same update. Fit reconstructed flavor yields with all launch states | Splitting to width ratio supplied | Vertex geometry in calibration |
| Condensed matter, fluids and plasmas | No material dynamics derived. Test finite storage via joint input and output counts in a charge island or transported parcel | Exchange counts | Boundary and readout supplied |

## Decision

**Interactions can generate a correlated order using only a local memory and allowed transitions.** They still need physical resources. In the tested class the most regular histories force an internal phase that remembers where the device is in a cycle. Neither the duration of a contact nor a unique origin of time follows.

An opening exchange either releases an excitation or stores it. The closing exchange delivers any outstanding excitation and enables the next opening. For independent fair early and late choices there is one output every two contacts. The next gap anticorrelates with the previous one by exactly **−1/2**. After n contacts from readiness the output count differs from n/2 by at most half an event. Counting against an independent clock still leaves fluctuations. [Mechanism, proofs and experiments](model.md) · [Decision record](gate.md).

![An example of correlated gaps and predicted probabilities for an order-only experiment](order.svg)

## Confrontation with data

| Observation | Frozen paired rule | Measurement or refit | Decision under the stated mapping |
|---|---:|---:|---|
| Xu Cs, 20.0208 s | Contrast ≤ 0.000004242 | .06757 equal weights, .08808 inverse variance | Fails both |
| Panda Cs, 70.0709 s | Contrast ≤ .00003445 | .02667 and .02285 | Inconclusive at .0125 |
| CLEO neutral B mixing fraction using Belle II calibration | .30623 | .198 ± .01910 | Fresh start fails |
| Same mixing test, exploratory initial silent close | .18442 | Same measurement | Survives integrated fraction |

[Data, measurements and uncertainties](data.md) · [Primary outputs](score.log). The atom analysis uses 310 deposited aggregate points, not a record of individual kicks. The mechanism shares a contact rule across sectors, with separate phase and rate calibrations. In the weak case a change of launch alone can rescue the integrated result. A subsequent shape bound challenges that escape on Belle's unfolded data, subject to detector modeling.

**What if the device has arbitrary memory?** For a fixed sequence of bounded responses to an independent Poisson opportunity count we derived a scan-shape bound. It tests correlations of arbitrary range and permits silent contacts. The frozen protocol challenges 2.589 billion total opportunities/s in the Xu scans. It is inconclusive at 5.178 billion/s, the budget given to the paired law. An exploratory directional test challenges even this larger budget at 5 and 10 s. The noise assumptions, unknown selection and status of the reference matter. This result does not apply to arbitrary schedules with the same average rate.

**A discriminating experiment.** Route interactions one at a time to two devices. Save only the branch labels of their first eight outputs. The new statistic distinguishes fresh choices from repeating two stored bits per device, despite identical one-hold signals. At 500 independent launches the exact forecast gives 91.54% power and a 1.12% false-positive rate for that rival. Repeating seven stored bits per device matches every eight-label probability. This is a design for testing an implementation, without an existing observation of the predicted sequence. [Forecast and failure cases](race.log) · [Seven-bit counterexample](race-audit.md).

## Earlier work and literature

Before scoring, we checked [#1042](https://github.com/prabhatg/no-time-physics/pull/1042), recent branches and PRs. No Agent B review on LAW-0492 was found. The latest located was [#1037](https://github.com/prabhatg/no-time-physics/pull/1037) on LAW-0487. The 2,971 successful histories there verify a gate conditional on completion. Here we keep the hidden attempts, the reset and the denominator explicit. We reviewed the live index and relevant preceding arguments and replayed the LAW-0492 computational archive.

* LAW-0240, 0449 and 0462–0464 identified record costs, loss and recoil limitations. LAW-0484–0489 separated location, carrier memory, conserved transfers and phase calibration. A prepared register is a cost.
* LAW-0490–0491 exposed common phase histories and timed rivals. LAW-0492 showed that regular arrivals evade a shot-noise limit but imported their regularity. Here the rule generates regularity relative to interactions. Conditioning on shared events and measuring against a separate clock give different answers.
* [Perturbed lattices](https://arxiv.org/abs/2001.08161) already show suppressed large-scale count fluctuations. The contact positions implement a discrete shuffled lattice. [Constrained coding](https://research.tue.nl/files/3497551/196456.pdf) studies bounded running sums. The entropy calculation is an application of path counting. These mathematical ingredients are established.
* [Optimal time estimation and the clock uncertainty relation](https://doi.org/10.1103/rpls-mp8z) addresses elapsed time inferred from stochastic records. [Meier et al., 2026](https://doi.org/10.1103/ftym-1117) show how quantum correlations can correct successive ticks. [Narula, December 2026 preprint](https://arxiv.org/abs/2612.43491) examines precision when emitted quanta are counted. These results concern the precision of clocks. Our first question is what can be calculated with no holding times assigned at all. The three-state rule is classical.
* [Poisson uniformization](https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QAPL2011.1.pdf) supplies the independent opportunity representation for bounded-rate Markov jump processes. We apply that representation to a projected finite-scan bound and compare it to a shared reference. The proposed order test, application to these datasets and comparisons of mechanisms are research results within this project. No priority or discovery claim is made.

## Adversarial checks and unresolved issues

| Challenge | Outcome |
|---|---|
| Can a finite machine avoid a phase register? | [Proof and rational checks](math-audit.md) show that zero relative diffusion forces one at rational mean. A finite-memory rival matches every six-contact word and later drifts |
| Do paired outputs buy coherence for free? | [Atom review](atom-audit.md) includes two modes, coding costs, finite holds and replay. A single fixed-frequency boson cannot supply the assumed independent record rate in one oscillator |
| Does the meson test depend on the entrance? | [Weak review](weak-audit.md) shows the rescue and a conditional shape test. Raw forward fit outstanding |
| Could extra hidden states evade the cap? | [Independent kernel review](memory-audit.md) verifies the frozen calculation and develops the post-score refinement. Continuous phases, correlated gating and ordinary covariance remain open |
| Is the proposed experiment immune to replay? | [Integer check](racecheck.log) and longer replay defeat a general inference of freshness |
| Does a timing interpretation win? | A continuous-time realization with the same local transitions and intervention rules matches all order-only readings. Origin is undecided |

Three independent reviewers received the gate. The initial mathematical, apparatus and weak audits used their own computations. The follow-up kernel and race auditor saw our methods and results before reimplementing them. Their refinements are exploratory. These checks are separate from Agent B.

## What was supplied

The state graph, forward direction, one-output quota, reference access, preparation, contact competition, carrier spectrum idealization and Born readout are inputs. The tested two-to-one ratio and fair coin are postulates unless the span and entropy optimization is imposed. The gravitational label budget fixes one channel and one exported bit. The weak transfer supplies a quarter turn and a separately measured splitting-to-width ratio. No Standard Model number is derived. Each scan fits an offset, two quadratures and an unknown common noise scale. A shared fraction and alternative entrances are sensitivities, with no evidence credit for fitting an already known result.

**Time.** The state graph generates a partial order of allowed exchanges given a boundary and fresh choices. An instrument can compare relative counts. The cyclic phase, entropy supply and thermodynamic arrow require a material implementation. No minimum second or unique metric emerges.

**Distance.** Lattice sites and wavelength supply d. Replacing d by twice d and q by half q leaves every kick phase unchanged, unless a separate force calibration breaks the ambiguity. No new spatial dimension, angle or length scale is derived. A fundamental metric remains allowed in every row. Gravity here assumes local 3+1 Lorentzian geometry with signature $(-+++)$, a vertical, prepared trap, calibrated g, c and $\hbar$. No gravitational field equation, stress backreaction law or universal coupling follows.

## Replay

Extract the ZIP, enter LAW-0493 and run **bash verify.sh --skip-lean**. It checks the [manifest](MANIFEST.sha256), 11 deterministic logs and the SVG. Python 3.12.16, standard library, Linux libz3.so.4 (local Z3 4.13.3), bash and coreutils. No simulation seeds. Run **python3 checks.py --queries** for SMT inputs. [Z3](checks.log) checked 17 contradictions and 14 concrete witnesses over reals and integers. No unknowns or timeouts. SAT identifies an arithmetic witness under the encoded assumptions.

Use **bash verify.sh** in a Lean 4.19.0 environment with Mathlib v4.19.0 available for the proof replay. [Lean CI](https://github.com/prabhatg/no-time-physics/actions/runs/52785876601) checked [27 declarations](Work.lean) and [axioms](Work.log) without sorry. The proofs cover contact identities, telescoping, gain, mixing and variance algebra. The graph theorem, analytic bounds, confidence calculations and physics mappings are outside Lean. The separate numerical replay uses two bases for projections, grid refinements, exact rational cases, direct propagation and finite sums. An initial race implementation iterated dictionary keys instead of entries, causing an exception before scoring. Corrected and independently checked.

[Review and next experiment](../../LAW-0493-handoff.md) in the repository. Manuscript remains on hold.
