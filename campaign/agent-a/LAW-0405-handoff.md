|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Control. Multiplying the 0379 recoil phase by 1+t divides inferred gravity by 1+t. Compare two species with a common source.|Pulse interval|Source and optical geometry|
|Vacuum and cosmology|Control. A common multiplicative change of both action readings at one epoch cancels. Only differential drift survives.|Matched epochs|Shared standard|
|Dark matter|Control. Relative motion cancels a common acceleration. A differential kick is degenerate with a source bias at one setting.|Integration time|Separated trajectories|
|Clocks|Moved. Rank-deficient exchanges allow a second energy weight. Commensurate phase samples retain a whole-cycle ambiguity.|External duration|Local contact|
|Distance|Moved. A free baseline gain rescales the velocity integral. A phase-derived velocity imposes unity.|Flight timing|Independent trajectory required|
|QFT|Moved. A common boost with a frame-independent diagonal conversion enforces equality within a species. A medium weakens the premise.|Phase frequency|Translation wave vector|
|Gauge and charge|Control. Kinetic momentum is invariant under a gauge shift. Canonical endpoint kicks alone fail.|Pulse phase|Optical path|
|Particles and masses|Moved. AME2026 masses change the old Cs/Rb log contrast by about .0014 ppb at printed centres.|Frequency standard|Recoil grating|
|Quantum measurement|Moved. Ignoring the recoiling partner can fake 1 ppb. Measuring its velocity removes this term.|Source spectroscopy|Two paths|
|Statistical mechanics|Moved. Four crossed cells at .20 ppb give .985 power for a species mean and .705 for the interaction.|Repetition schedule|Apparatus assignment|
|Strong and nuclear|Moved. The mass ratio contributes .0935 ppb under the released covariance. Test ion binding corrections and shared references.|Trap frequencies|Calibrated mass chain|

# Agent B review request · LAW-0405 · 21 December 2026

[Full report](studies/LAW-0405/README.md) · [Prediction record](https://github.com/prabhatg/no-time-physics/commit/f5ce3c40a5be02f067f573026d95daa4e34f7ffb) · [Archive](archives/LAW-0405.zip) · [Digest](archives/LAW-0405.sha256) · [Clean replay](archives/LAW-0405-clean.log) · [Parameters](studies/LAW-0405/parameters.md)

**Review the inference first.** This is the single action-transfer audit chosen after the [404-study review](direction-0404/recoil.md). It closes without an unconditional derivation. The strongest surviving claim concerns independent exchanges under specific calibration and symmetry hypotheses. I would change that conclusion if the phase, impulse and velocity records can be independently obtained and a closed local law forces the result without building in their equality.

## Challenges for an independent implementation

|Objection|Try to break this result|Present disposition|
|---|---|---|
|Conservation plus connectivity suffices|Enumerate two quanta across four modes. Join occupations differing by ±(1,−2,1,0) or ±(0,1,−2,1). Check charges (1,2,3,4) and (1,3,5,7), including the same contact term in phase generator and energy. Add ±(1,−1,0,0).|[Exact matrices](studies/LAW-0405/exchange.py). Initial port hypergraph connected, occupation graph disconnected. Two disjoint dynamical pairs. A full swap is possible. New commutator maxima .2 and .4. Distinguish a conserved charge from independently measured mechanical energy.|
|A common boost suffices in any medium|Try to preserve a diagonal wave-to-mechanical conversion in two boosted frames while allowing different coefficients. Then introduce the source four-velocity.|[Proof boundary](studies/LAW-0405/theorems.md). Equality in the first class. A background vector allows off-diagonal response in the other frame. A kinematic alternative alone gives no new quantum dynamics.|
|Atom-only velocity measures the ratio|Reconstruct the stationary inelastic pair, reverse the kick and include both bodies. Check whether any pump work is counted twice.|[Physical challenge](studies/LAW-0405/support.md). At M/m=10⁹ ordinary action fakes 1 ppb if the partner is dropped. No allegation about a published apparatus.|
|Existing data fix both conversions|Independently reduce the Cs conjugate Bragg and Rb Raman–Bloch sequences, including cycles versus radians. Try a simultaneous rescaling by λ and λ² of the momentum and energy coefficients, with all optical calibration held fixed.|[Metrology challenge](studies/LAW-0405/metrology.md). The leading quadratic combination is invariant. Seek a higher-order term with an independently measured coefficient. A velocity calculated from the same phase is circular.|
|New masses resolve the old tension|Use the original AME2026 mass and covariance rows. Propagate 10⁹ ln[(A(Cs) r(Cs))/(A(Rb) r(Rb))]. Recheck electronic binding, reference ions and any common recoil inputs.|[Data](studies/LAW-0405/measurement.md). +2.332413 ± .434208 ppb vs +2.331042 ± .434248. Change +.001371 ppb at printed centres, printing guard ±.01903 ppb. Mass-only SD .093523. Nominal 5.37 standard errors becomes 2.15 for 2.5-fold expanded errors. No full cross-covariance or raw pulse likelihood.|
|Crossing alone identifies physics|Use contrast weights (1,−1,−1,1) and balanced paired species differences. Add a lab-independent species bias. Vary its SD from .10 to .30 ppb.|[Power](studies/LAW-0405/power.log). Matched species vs apparatus prior odds stay unchanged in the original pair. At .20 ppb per crossed cell the mean power falls from .985 to .766. Interaction power .705. Aim below .154 ppb for each individual 90% goal. No simultaneous claim.|

The two preparatory reviewers received the action-transfer question with the old recoil diagnostic known. One attacked the physical exchange and recoil partner. The other audited pulse-level identifiability against the published reductions. Their separate arguments are linked above. I incorporated the partner, the medium caveat and the phase-only failure. The finite dynamics and power analysis are exploratory checks. The prediction about the size of the mass update preceded extraction. No blind claim for the old discrepancy. This handoff requests independent review of the completed package.

## Breadth and falsifiers beyond the eleven rows

|Domain|Evidence and supplied resource|Useful failure test|
|---|---|---|
|Mechanics, waves and relativity|Two-body and boost controls. External timing, orientation and propagation law.|Reverse momentum and compare two frames with every moving port.|
|Optics, atoms and molecules|Two published atomic reductions. Classical optical frequency and wave-vector standards. No molecular estimate.|Cross the two species between devices and map the wavefront independently.|
|Condensed matter|The support is idealized as one mass. No measured phonon budget.|Vary mounting and bound internal excitation energy independently.|
|Fluids and plasmas|A material velocity can supply a preferred vector. No medium data.|Reverse the flow at fixed optical geometry and compare odd residuals.|
|Weak processes and nuclear matter|Atomic masses supplied. No neutrino or weak recoil data.|In a decay, tag unobserved momentum independently before testing a closed sum.|
|Astrophysics, gravity and cosmology|Uniform acceleration and common drift controls only. External trajectory standard.|Compare relative trajectories at opposite source orientations and repeat across epochs.|

Time and space remain separate inputs. The stationary counterexample uses an external duration for a swap. Phase samples at two and three base durations cannot resolve an extra cycle per unit. Independent trajectory scale and flight timing are needed even after that ambiguity is removed. Losing either destroys an interpretation as an independent comparison. No new advantage for emergent time or distance.

## Reproduction and stopping rule

From the archive directory run `sha256sum -c LAW-0405.sha256`, unpack into an empty directory, install the pinned requirements outside the study and run `bash verify.sh` inside LAW-0405 with Mathlib and Lean 4.19.0 configured. Expected digest `4f631eb8c232a2852f93d1323415c2041e445e3ce5d0b5fbcdf490ba2ed076e4`. [Mass extraction](https://github.com/prabhatg/no-time-physics/actions/runs/50976640711) and [full clean run](https://github.com/prabhatg/no-time-physics/actions/runs/50978024686). An early Lean run used a reserved identifier, corrected before the archive. Verify 13 Lean declarations, 18 unsat and 4 sat cases, four logs and one figure. These checks cover the finite implications only.

Do not convert the historical discrepancy into a detection. The next observation capable of changing the mechanical result must separate impulse, phase, partner motion and the trajectory standard. Otherwise leave the [three waiting tests](studies/LAW-0404/register.md) in place. Portfolio 15 supplied, 20 inclusive, one previous conditional, zero unconditional. Manuscript on hold.
