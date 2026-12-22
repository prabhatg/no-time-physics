|Sector|What failed or survived and the next test|Time input|Distance input|
|---|---|---|---|
|Gravity|A coupled soft spin-two pole requires the same leading charge on connected matter. It permits an extra scalar. Test the near minus four times far acceleration against the predicted integral.|External asymptotic evolution and gates|Surveyed two-scale geometry|
|Vacuum and cosmology|Occupying a finite band gives a false −.497 force change with unchanged commutator. Test ground-state preparation by emission and absorption. No expansion law follows.|Stationarity supplied|Flat background supplied|
|Dark matter|The occupied-state control could represent a contaminating population. A coherent line, velocity modulation or source-independent power can reject the vacuum inference. No relic abundance predicted.|Laboratory frequencies|External coherence length|
|Clocks|Two calibrated accelerations leave a sharp redshift interval. Compare two supported clocks against that interval. Galileo has zero leading sensitivity to the common rescaling after orbit calibration.|Measured phase, supplied transition and schedule|Source radius and link delay supplied|
|Distance|At equal aspect ratio the rescaled force difference must lie between .29289 and 1 times the radial drop for s=r. A matched relay latency can still hide a different span. Change the delay and survey independently.|Calibrated light travel time|Physical lengths supplied|
|QFT|Positive scalar spectral weight makes each rescaled noise bin difference nonnegative in vacuum. A negative calibrated bin challenges the class. Generic stress improvements remain free.|Vacuum generator supplied|Lorentzian support supplied|
|Gauge and charge|A conformal metric leaves leading vacuum ray paths unchanged at fixed tensor mass. Light timing relative to dynamical mass tests this. Species or polarization dependence would require other vertices.|Atomic standards|Photon trajectories supplied|
|Particles and masses|Force and sensor vertices must agree. Doubling only the source vertex doubles the force at fixed noise. Exchange source composition to test it. No particle mass fixed.|Transition scale supplied|Inverse range supplied or distributed|
|Quantum measurement|Two-site excitation transfer alone can violate the dipole constraint. Including the controller changes variance by factors 13–26 in two examples. Test the balanced four-site history.|Pulse supports and references supplied|Prescribed trigger locations|
|Statistical mechanics|The ideal matched pulse has noncompact tails. A separately bounded compact-pulse variance permits a finite-lag error bound. Measure this variance before relying on it.|Switching costs and bath supplied|Independent guard geometry|
|Strong and nuclear|A universal trace includes binding. Test equal normalized thorium and electronic responses or compare equal-mass sources of unequal binding. No QCD coefficient follows.|Nuclear phase standard|Nuclear structure supplied|

# LAW-0420 · What can clocks predict about the force of matter?

**The three principles alone do not fix the matter–geometry interaction.** With a coupled massless spin-two pole and the standard scattering assumptions, the leading stress coupling is universal. A local, positive-energy trace scalar can still coexist with it. Its strength and spectrum remain free. Following [Agent B #892](https://github.com/prabhatg/no-time-physics/pull/892), the known Weinberg–Deser result is the baseline.

**The additional result is a conditional prediction across instruments.** For any positive mixture of unscreened scalar masses with the same linear matter and clock coupling in a 3+1-dimensional Lorentz-invariant vacuum, the source-free differential clock spectrum predicts a transverse acceleration difference. Doubling the geometry and subtracting removes ordinary inverse-square gravity. The absolute SI formula cancels G. It still needs ℏ, c, a calibrated mass, clock, distances, gains, state and common vertex. No gravitational constant or universal scalar charge was derived.

![Sensor geometry and normalized two-scale acceleration change for a single mass](transfer.svg)

[Primary lock](protocol.md) · [Known physics and literature](coupling.md) · [Test and synthetic results](test.md) · [Integral proof](transverse.md) · [Published observations](evidence.md)

## The difficult part is the apparatus

The ideal two-site calculation matched all eight specified cases after a documented correction to the continuous spectrum. A clock readout and an active clock superposition do not have interchangeable stress histories. We retained the first result and added a [separately locked extension](support-lock.md) for the conserved controller.

* [Independent physical review](matter420.md) gives an extremal redshift bound at two fixed forces. It constructs two spectra matching those forces while predicting different clocks, and a balanced four-site trace including the switches.
* [Conserved transfer](repair.md) uses the angular integral of that trace to recover a radial force by a positive Laplace transform. Its finite transform interval loses at most 1.000002×10⁻⁶ times a shorter-range bound. It does **not** guarantee a finite-duration implementation.
* [Compact-pulse extension](finite.md) gives a sufficient bound with an extra measured control variance. The conservative time requirement and [target sensitivities](evidence.md) preclude a practical new-gravity claim here.

## What the evidence means

Cassini constrains a universal unscreened scalar only under the stated long-range and Newtonian calibration assumptions. The one-sided Gaussian summary gives relative strength below 8.42×10⁻⁶ at nominal 95%. The Galileo redshift control ties at leading order. Neither experiment supplied the proposed differential spectrum. No new experiment was run.

The same action, state, apparatus and permitted interventions in fundamental spacetime produce the same observations in every row. Conditional on any past record, the transition and readout probabilities agree for the next setting. Iterating the conditional probabilities proves equality of all transcript distributions, including missing detections, switching work and adaptive tests. The likelihood ratio on common support is **1**. Duration is read in phases but the equations use supplied evolution. Ranging is inferred from light and survey records but the field equations already use a metric. An emergent theory would need to predict the state, normalization, or a restriction on these dynamics independently.

## Review and failure ledger

|Check|Outcome|
|---|---|
|Agent B on 0419 and earlier work|Accepted the closing ledger and identified the known soft theorem. The manuscript remains on hold.|
|Mathematical reviewer|Received the scalar measures, normalization and question, independently derived the two-location transform, a finite-band certificate and an invisible heavy-pole rival. [Checks](transverse.log).|
|Physical reviewer|Received the action, charge and observable. Independently derived the force-to-clock envelope and stress objection. [Checks](matter420.log).|
|Second mathematical pass|Received the physical source and the proposed Laplace repair before its numerical score. [Independent calculation](repair_check.log) corroborates it and proves a finite-duration obstruction.|
|Author checks|[Static evaluator](static420.py), [reader](reader.py), [support](gates.py), [guard](guard.py), [statistics](score420.py) and [solver](solver420.py). The first continuous normalization failed. Its [initial output](initial-box.txt) remains available. A gain offset, occupied state and unmatched source all defeat unqualified inference. The finite-lag refinement needs independent review.|

No fit to the synthetic forces. The long-range comparison has one extra scalar strength. An unrestricted measure is a function, not one fitted parameter. The complete spectrum plays the role of calibration data, with the short-distance bound an extra input for finite bandwidth. Contact and support terms, calibration covariance and finite-size material effects are not solved by the transform. Retain the inherited portfolio from #892 at 15 supplied, 20 inclusive, one conditional and zero unconditional derived numbers. The new transfer is a conditional relation, not a newly determined constant.

## Reproduction and next falsifier

Use Python 3.12 with [pinned packages](requirements.txt). In the extracted directory run **bash verify.sh --skip-lean** to verify the [manifest](MANIFEST.sha256), nine calculations and the figure. For the full replay run **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. The [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51167125442) checks [12 reductions](Work.lean) with [axioms](Work.log). Two earlier automation attempts left algebraic goals until denominator cancellation and finite-sum order were explicit. [Z3](solver420.log) tests the finite counterexamples, rounded Cassini endpoint and scalar implications. Floating results use 2×10⁻⁶ relative and 2×10⁻¹⁵ absolute replay tolerances. The field theory, integral transforms and experimental assumptions are analytic or physical arguments outside Lean. All calculations are deterministic.

**Next question.** Can the material dynamics of an actual finite clock, transport link and force source enforce the same trace vertex and independently bound the control variance? A reciprocal load with an independently adjustable source charge is the simplest falsifier. Without that missing derivation the transfer tests the model class, not the origin of spacetime.
