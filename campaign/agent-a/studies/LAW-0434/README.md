|Sector|Result and test that could fail|Duration input|Length input|
|---|---|---|---|
|Gravity|Common massless propagation predicts zero propagation lag. Compare with GW170817 after emission uncertainty. No Einstein equation.|Detector clocks and source prior|External baseline|
|Vacuum and cosmology|Each transferable localized vacuum probe must share the lower-bounded frequency directions. Test anisotropic spectral tails. No expansion dynamics.|Native ground-state signs|Separate cones supplied|
|Dark matter|A hidden sector with only one-way contact need not register. Test both conversion directions. No relic prediction.|Return protocol|Contact supports|
|Clocks|An input-dependent loop bias must accumulate across a growing range. Recheck independently varied launch delays.|Native label differences and lap count|Fixed test apparatus|
|Distance|A second path must have the same linear map on displacements. Compare beam shifts off the calibration grid.|Stop rule supplied|Native offsets and sensitivity norms|
|QFT|Under localized pure transfer the cone is fixed up to registration. Try distinct characteristic speeds with mixing.|Spectral phases|Sector supports|
|Gauge and charge|Even number-conserving transport can carry pairs farther than single excitations. Test charge-neutral or equal-charge encodings. No gauge dynamics.|Prepared gate sequence|Ring support|
|Particles and masses|A whole family imposes a spectral constraint. Vary masses and smearing to defeat finite matching. No masses predicted.|Frequency labels|Smearing scales|
|Quantum measurement|Partial swaps can hide losses in successful events. Count every trigger and test for a parity bypass.|Pulse area and resets|Input and receiver modes|
|Statistical mechanics|A reset-independent map obeys the bound. Test memory by shuffling launches and varying the bath. No heat coefficient.|Independent trials|Device geometry|
|Strong and nuclear|A composite probe outside the calibrated span may evade translation tests. Vary particle number and binding. No nuclear force prediction.|Supplied preparation order|Composite localization|

A fundamental metric with the same records is allowed in every row. Tests outside the modeled sectors are proposed checks and carry no data credit.

# LAW-0434 · Can interactions create shared spacetime and a universal speed?

**Decision.** Interaction by itself fails. Stable repeated transfer of a full family of physical records forces a shared rule for displacements on the calibrated families. Adding positive energy and strict localization for particular pure quantum probes also aligns their causal cones. A many-body counterexample defeats the inference to a universal speed for every possible operation.

The first result answers item 1 of [Agent B's gate](prior.md) conditionally, with arbitrary finite dimensions, no rank choice, no assumption of complex amplitudes and no common translation group at the start. Each sector already has its own continuous settings. We have not derived spacetime from a collection of interacting systems with no prior notion of displacement.

[Opening protocol](gate.md) · [Review and literature](prior.md) · [Translation proof](composition.md) · [Cone proof](cone.md) · [Counterexamples](attacks.md) · [Laboratory and data](observations.md)

## The physical idea

Pass a preparation from one system to a second and back, possibly through other systems. A preparation carries its own label through its physical state, without an auxiliary message reporting the label. Each receiver has its own scale, coordinates and way to distinguish nearby preparations. A return delay identical for every input is harmless for ranging by differences. What happens if the offset depends on where or when we launch?

Let T be one trip around the loop. Measure the largest difference between any two return biases after n laps,

$$
\Delta_n=\sup_{x,y}\|(T^nx-x)-(T^ny-y)\|.
$$

For a fixed deterministic channel, two preparations cannot become easier to distinguish. With the stated homogeneous sensitivity and full-family assumptions this implies a nonexpansive label map. If the one-lap spread is finite then

$$
\boxed{\Delta_n=n\Delta_1.}
$$

Consequently, requiring sublinear spread across the full label range forces each closed path to give a constant offset. Each edge must transmit label differences by a linear isometry. All routes between the same two systems agree on differences. Even the systems' label dimensions must agree. They may disagree on origins. The proof uses no preferred photon, atomic frequency or external synchronization between systems. The stability condition is a postulate. It is especially demanding for an irreversible interaction, since no distinguishability of these labels may be lost on the stable loop.

![Effect of expanding the range of launch settings](drift.svg)

## What a laboratory can actually test

A finite interval by itself can produce a false success. In the clipped example the bias spread saturates at 4 on a fixed interval, yet grows to 128 when the tested range expands. An independently checked inequality needs only four one-lap offsets to predict a lower limit for a later two-point comparison. With the specified half-unit offsets, the eight-lap difference must be at least **7.27941**. The model gives 8. See [the four-point calculation](composition.md) and [simulation](loops.log). The full equality also follows from earlier work on nonexpansive maps. The finite test does not assume access to infinitely many measurements.

**Time.** A common displacement rule lets clocks transport differences if their readings form the calibrated family. It selects no time axis, tick or irreversible arrow. At integer launch times a rival can agree exactly, then become orthogonal half a tick later.

**Distance.** Path-independent differences give a shared displacement space, with no meter or spatial interpretation built into its positive sensitivity norm. A separate spatial rival changes a half-step while keeping every sampled time reading. The [49-input checks](finite.log) isolate the two errors. Neither label is derived from counts of events.

## The additional physics needed for a light cone

For localized pure tags in the positive-energy class of LAW-0433, the native future consists exactly of directions along which that tag's spectral frequencies have a lower bound. This criterion survives a constant shift of frequency. Stable transfer preserves inner products up to phases and converts the spectra up to that shift. The result is a common cone for the selected probes. If the cones are Lorentzian, their common structure fixes relative lightlike directions with an overall scale still free. The mechanism selects neither a Lorentzian signature nor three spatial dimensions.

A unitary can preserve the vacuum, the calibrated one-particle states and total energy and momentum, yet shift a pair by an arbitrary distance. The [ring test](transfer.log) shifts a pair seven sites and correctly transfers every one of 19 single-particle preparations. This operation is nonlocal. It exposes a missing implementation law. Universal protection would require a bound covering the entire physical intervention algebra, including composite systems and intermediate devices.

## Observation and inference

Under additional common propagation assumptions the GW170817 photon lag is consistent with zero propagation offset. The [predictive timing comparison](observations.md) gives p = .348 for an intrinsic delay uniform from 0 to 10 seconds. At 40 Mpc the nominal power at a fractional speed difference of one part in a quadrillion is .437. Allowing delays of either sign lowers power to .231. The event supplies no measurement of the transfer law. No device experiment was run.

A fixed spacetime can host the same converters, tag statistics, supports and detector errors. A model with fundamental time and relational space can also reproduce the same records. For each comparison condition on the chosen launch labels, use identical normalized apparatus priors, for example uniform efficiencies on [0,1], and identical log-uniform clock and rod scales on [0.1,10] in reference units. Use the same emission prior in each paired timing comparison. The Bernoulli and timing likelihoods then agree pointwise and there is no additional fitted parameter needed for a fundamental origin. **Time, distance and joint LR and BF each equal 1** on common support. A mixture of origins has information rank zero and power equal to size. A comparison of equal and unequal propagation speeds is a different inference.

Twenty-three matched comparisons since 0412, with no accumulation of independent evidence. Ledger unchanged at 15 supplied, 20 inclusive, one conditional and zero unconditional derived numbers. Planck's constant enters the chosen pulse-area convention, with no absolute action conversion derived. Manuscript on hold.

## Checks, scope and next decision

|Challenge|Disposition|
|---|---|
|Remote recurrence and hidden continuity|Closed graph and interval proof with independent mathematical review|
|Finite observation range|Four-point bound survives. Full stability remains unverified|
|Prepared many-body states|Physical review supplied an explicit counterexample. Universal signal claim fails|
|Real and quaternionic rivals|Field-independent argument survives. Complex selection remains open|
|Detector failures|At 1% known background loss the ideal loss discrimination design falls to 3.63% power|
|Optics, atomic clocks and condensed matter|Test optical conversion and material timing independently. Pulse area and medium are supplied|
|Fluids and plasmas|Compare directional modes and background drift. A moving medium can violate the homogeneous probe assumptions|
|Weak interactions, nuclear matter and cosmology|Require a return channel and independent clock and baseline before exporting the result. No new dynamics|

[Lean](Work.lean) · [13 axiom reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51339580735) · [Z3](solver434.log) · [Archive](../../archives/LAW-0434.zip) · [Digest](../../archives/LAW-0434.sha256) · [Clean replay](../../archives/LAW-0434-clean.log)

Lean checks the scalar reduction, telescoping inequality, two-sided combination, radius limit and related algebra. Z3 returns 21 UNSAT and five SAT on its listed real constraints. Continuity, spectral analysis and implementation claims remain mathematical and physical review items. A Python counter initialization error was corrected before Z3 ran. Tiny timing likelihood ratios were recomputed in log space to avoid underflow. Extract the archive, enter LAW-0434, install [pinned packages](requirements.txt) with Python 3.12 and run **bash verify.sh --skip-lean**. For proofs run **bash verify.sh** in a Lean and Mathlib v4.19.0 environment. Manifest, solver and figure checks are exact. Other numerical logs use relative tolerance 2 × 10⁻⁶ with absolute floor 10⁻⁶⁰.

**Proposed LAW-0435.** Can a finite-resource interaction make the calibrated probes sufficient to constrain every allowed local operation? Start with the hidden pair translation. Require an explicit dynamical mechanism that either charges time for it or excludes it without silently assigning supports by a pre-existing metric. Test energy-limited approximate transfer and detector loss before extrapolating. Other options are the combined laboratory package or a synthesis if the manuscript hold is lifted.
