# LAW-0295 · Can matter and light keep the same dispersion after quantization?

**A single nearest-link construction gives the same free spectrum and a positive Euclidean transfer. The first quantum correction separates the fourth-order terms with opposite signs.** We can cancel the difference at one subtraction scale. A second calculation at a different scale exposes the lack of protection. This is a result for a specific lattice model. There is no experimental discovery or completed unification.

We checked [B #626](https://github.com/prabhatg/no-time-physics/pull/626) and the comments on [parent #627](https://github.com/prabhatg/no-time-physics/pull/627) first, and replayed the parent including Lean. No newer review appeared by report preparation. We follow B's isotropic lattice suggestion through positivity, real-time reconstruction, chirality and radiative corrections. U remains the unimodular reference, E a prior and A optional. A gravitational action for the new lattice is still missing. Manuscript held.

## Predictions, scores and decisions

[Initial predictions](forecast.md), [loop follow-up after reviewer input](loop-plan.md), [local deformation](tilt-plan.md) and [independent geometry comparison](geometry-plan.md) precede the corresponding author tests. The reviewer-proposed walk and source counterexample are exploratory. Score by $2p-2\Delta\log L$ for additional continuous parameters beyond calibrated charge, light mass, normalization and units. With no data likelihood only the equal-likelihood penalties below are meaningful. Count critical subtraction separately as one tuning even if computed from a masslessness condition. Choosing a regulator for calculation is free. Choosing a physical matching scale by fitting would cost 2 more. Unknown orientations, if fitted, add 2 per angle.

| Candidate | Incremental cost | Prediction and decision |
|---|---:|---|
| Relativistic baseline | 0 | Zero vacuum quartic, retained observational rival |
| Parent shared rational kernel | 2 for scale | Leading speed sensitive to quantum correction, instantaneous tail retained |
| Parent Wilson | 2 for spacing, +2 for free anisotropy | Isotropic leading speed protected, quartics split already at tree level |
| Parent improved derivative | 2 | Matches free quartic, fails positive spectral weight twice |
| Eight-generator site field | 2 for spacing, +2 if critical coefficient free | Exact free match, positive transfer, predicted opposite hard logs confirmed, four tastes |
| Same field with tilted even directions | +2 for r | One-scale match possible, fixed tilt fails across the projection family |
| Positive-weight extra copies | +2 per free weight | Cannot remove the log split in this class |
| Direct real-time updates | 2 for spacing at fixed τ | Strict range, exact target on at most one-third of the states under arbitrary direct links |
| Static source rival | +2 per free profile | Alters the static inference with unchanged waves |

The imposed sterile mass stays at 3 GeV. Four historical fitted thresholds retain penalty 8. No new empirical fit was made. The choice of link measure, four tastes, vacuum, discrete axes, gravitational constraints, phase per action with ℏ=1 and absolute units remain assumptions.

## Three tests on the same kernel

1. [Transfer and chirality](transfer.md). Pair each odd sine with a separate even Clifford generator. Their squared length is exactly the Wilson photon symbol. A coherent-state construction gives a positive transfer including a local tilt. The physical reviewer found a sharp mode-count bound for a different, strictly causal real-time update. We verified the saturating six-mode example and a transition into or out of its extra bands.
2. [Quantum calculation](loop.md). At criticality the axis logarithms are $+2/3$ for matter and $-4/15$ for light in units of $e^2\ln(1/\mu)/(8\pi^2)$, a difference of $14/15$. At illustrative $\alpha=1/137$ fitting r at μ=.03 leaves a projected difference of 0.00368748 at .001. The conditional threshold moves from photon conversion toward charged-particle emission. The complete infrared observable is unresolved.
3. [Clock, distance and experiment](records.md). Exchange of axes predicts equal decay and screening gaps in step units. A point-source static potential and the photon travel delay have a ratio of leading correction coefficients +1 on axis and −1 on the body diagonal. One source smearing changes the x result to +2. Comparing sources tests the extra assumption.

## Eleven sectors

P denotes a conditional model prediction, I an input and F a fitted quantity. R denotes records or counts. B denotes imposed background structure, calibration or dynamics. The last column asks whether a fundamental metric with the same record statistics remains possible.

| Sector | Change or carry | Duration | Length | Metric allowed |
|---|---|---|---|---|
| Gravity | P axis potential correction +1/4 if the static operator is shared. No Einstein constraint derived | R phases + B lapse | R offsets + B kernel and scale | Yes |
| Vacuum and cosmology | P photon delay 1/6 on diagonal retained. Expansion unchanged | R arrivals + B source and expansion | B cosmological geometry | Yes |
| Dark matter | I 3 GeV unchanged, no relic yield from extra modes | B production history | B geometry | Yes |
| Clocks | P decay to screening gap ratio 1 in symmetric channels | R phases + B transfer and calibration | R site counts + B equal weights | Yes |
| Distance | P inferred spacing 1.001413 at 32 axis sites in unit-spacing test | R round trips + B gates | R potential and offsets + B profile | Yes |
| QFT | P two negative residues in the short improvement, positive alternative constructed | B reconstructed evolution | R modes + B lattice | Yes |
| Gauge and charge | P hard quartic log difference 14/15 | R tracks + B exposure | R momenta + B units | Yes |
| Particles and masses | P four light tastes, chiral obstruction. F four older thresholds unchanged | B energy standard | B spacing | Yes |
| Quantum measurement | P driven transition factor .12934 at q=.75 | R launches + B phase drive | R channels + B wave vector | Yes |
| Statistical mechanics | P at most 1/3 of walk states on target dispersion, occupations unspecified | R updates + B step | R hops + B graph | Yes |
| Strong and nuclear | P earlier compact coefficient −.00261633 unchanged. No color or nuclear calculation here | B Hamiltonian | R cells + B spacing | Yes |

**Time.** Rotating Euclidean time into a spatial axis compares correlation counts. The rotation assumes a common unit. It does not generate a physical tick or remove the factor-two clock degeneracy.

**Distance.** Potential and propagation can calibrate a relative spacing after specifying the source and standards. The graph and its conversion to meters are supplied. A metric reproducing these records remains viable. Earlier center-twist cancellation still does not by itself diagnose color confinement or spontaneous Polyakov-loop ordering.

## Verification and open challenges

* **Lean proved** [35 declarations](Forms.lean) with [axiom report](Forms.log). These cover Clifford norm and tilt algebra, transfer and residue implications, numerator reduction, integration-by-parts consequences, signs, conditional rank budget, timing and length degeneracies. They do not formalize the path integral, positivity reconstruction, Laurent minor argument or the full one-loop derivation.
* **Certified** [16 Z3 exclusions and 9 checked witnesses](gates.log) with [inputs](smt/), [Arb heat integrals](heat.log), [static tests](geometry.log) and [ghost intervals](tree.log). The negative-weight witness is an algebraic control without a positive physical interpretation.
* **Analytical and exact** derivations in the three notes, independent exact sphere averages and finite Clifford algebra. **Numerical** [grid refinement](angles.log), [vertex contractions](vertices.log) and [driven walk](tree.log). Two independent reviewers checked the loop contractions and additive critical term. The mathematical review led to the angular cross-check and the physical review to the transfer and strict-range challenges. Finite-projection dependence, infrared completion and gravity remain open.
* **Replay** with Python 3.12 and [pinned packages](requirements.txt), Lean and Mathlib 4.19.0 and Z3 4.15.4. Set MATHLIB_ROOT to a built Mathlib tree. Run **bash verify.sh** from this directory, or **bash verify.sh --skip-lean** to omit recompilation. [Manifest](MANIFEST.sha256) covers inputs, outputs and replay code. Earlier studies use repository links.

**Next decisive test.** Compute a gauge-invariant finite-volume threshold or dressed spectral edge at two physical momenta after a single calibration, with soft and hard regions combined. Challenge it with a different positive interaction vertex and test whether a chiral projector preserves the common leading cone. Compare the static and wave source responses including loop corrections. Retain the signed eight-site sum, compact bulk and nonlinear gravity questions.
