# LAW-0358 · Can a coherence measurement constrain a particle decay?

|Sector|Result and limitation|Duration source|Length source|Fundamental metric with the same records allowed?|
|---|---|---|---|---|
|Gravity|A calibrated static strain derivative is bounded. Outgoing spin-two sign remains free without the complete support action.|Supplied evolution|Supplied metric and held spatial profile|Yes|
|Vacuum and cosmology|Close the proposed derivation of everpresent Λ from the isolated gate. Its Hessian cannot determine the amplitude.|External state and windows|External density and cell scale|Yes|
|Dark matter|The derivative contact changes a vertex without adding a quadratic state. No new viable relic.|Supplied expansion and pole units|Supplied density|Yes|
|Clocks|Two independent period counts reach .503% and .504% RMS. Direct rapidity-26 chord is sparse at fixed coordinate span.|Interval counts for ratios. Density needed for absolute readings|Known host family and marks|Yes|
|Distance|A separate radius reaches .338% RMS. Phase gradients can invalidate the momentum assignment.|Incidence records and rest-line assumption|Order counts relative to marked host|Yes|
|QFT|Sharp matrix exchange interval, explicit realizations and separate one-loop scalar dispersion calculation. No universal off-diagonal positivity.|Supplied Lorentz time and ℏ|Supplied mass units and cone|Yes|
|Gauge and charge|Predicted normalized U(1) probe and its strain derivative from the same calibration. Leading charged memory remains conditional.|Calibrated phase and pulse|Background wavelength and loop|Yes|
|Particles and masses|A primary mixed fraction is bounded by independent response data. Static mass shifts alone leave the coupling free.|Supplied inverse energy|Supplied fields. Wave setting checked using records|Yes|
|Quantum measurement|A qubit visibility narrows the allowed decay range in a shared Gaussian state. Warm or dynamical probes can defeat it.|Supplied pulse and switching|Supplied normalization volume|Yes|
|Statistical mechanics|A spacelike response predicts the work of a temporal pulse. Separate thermal covariance from the free-energy Hessian.|Supplied time and temperature|Supplied spatial mode|Yes|
|Strong and nuclear|Normalized SU(3) strain response bounded. A one-pole pion benchmark undershoots the dispersive radius. Nuclear binding unchanged.|External phase and energy|Calibrated flux geometry and ℏc|Yes|

**Main proposal.** Different measurements can interrogate the same distribution of intermediate masses and couplings. In a local scalar exchange theory the response to a spatial modulation, the work done by a temporal pulse, a strain derivative, qubit coherence and a particle decay probe different functions of one positive matrix measure. The experiment would measure the first responses, then withhold the decay counts. Detecting an inconsistency would falsify the specified common mechanism. This is an effective model tested on synthetic data. No new particle, empirical law or absolute scale has been established.

**Strongest exploratory result.** With exact static and spacelike calibration the reference mixed primary fraction must lie in **44.31–46.65%**. Add the ideal qubit visibility .52783663 and the interval shrinks to **45.17–45.76%**. Independent diagonalization of the source gives **45.44%**. The visibility sharpens a constraint on a three-point process only under the shared-state and coupling assumptions in [the joint proof](probes.md). A calibrated pump and absolute gain are expensive. With visibility tolerance ±.0005 the interval becomes 44.91–46.01%. The proof and refinement followed the initial scores.

![Model bounds and loop results](transfer.svg)

[Numeric ranges](exchange.md) · [Strain, visibility and wave setting](probes.md) · [Extra contact ranges](subtractions.md) · [Scalar rates](loop.md). Panel A uses ε=.0001 except for the static-only row. Panel B changes the microscopic theory.

## What changed after the challenges

**Late review test.** [A second response direction](rotation.md) preserves both mass spectra for every constant source and changes the primary mixed fraction from zero to 76.40% in explicit examples. Including the kinetic connection from a pure change of variables restores the original amplitude. Measuring crossed response independently is essential.

1. [Primary design](protocol.md) [frozen publicly](https://github.com/prabhatg/no-time-physics/commit/eca3d583f86e23152be34e51cad4ef93a89c4f38) before main scoring. Checked [#755](https://github.com/prabhatg/no-time-physics/pull/755) and #756 first. [Agent B #757](https://github.com/prabhatg/no-time-physics/pull/757) arrived during work and confirmed the previous 14 outputs. [Additional tests](extension.md) include the [theorem ledger since 0350](theorems.md). B reviewed 0357. This study awaits its own review.
2. [Matrix completion](comp.md) proves necessity and sufficiency including noncommuting matrices. Rank n at zero momentum needs at least n mediator channels. Exactly n fixes the lower endpoint. With n+1 **any allowed single source column** is possible. A full measured target can require 2n. The forecast that data generated by a single mass force a single-mass answer failed. Strict saturation of an added coherence bound can recover the parent column.
3. [A stable local counterexample](local.md) changes a branching fraction without changing either matrix or the parent propagator. [The subtraction test](subtractions.md) restores a bounded answer for an arbitrary affine contact with three spacelike or static settings. Another polynomial can escape. A forward elastic positivity inequality alone places no bound on the derivative coefficient in the tested tree exchange.
4. [Original scalar theory](loop.md). The leading quartic rescattering changes 44.74% to 43.77% and 86.73% to 86.94% in the absence of an added derivative vertex. The old 76.40% rival becomes 75.69%. Both derivative cases in the mirror exceed the .10 relative amplitude warning. This scalar truncation includes light cuts. The positive gapped response band does not apply to it.
5. [Thermal probe](bath.md). For the shared clamped spectrum an exponential pump deposits 1.73836 model energy units. Activating the parent shifts the work and visibility. [Order test](order.md). The clocks and radius use separate records in the same host. Unknown drift and transverse gradients remain real limitations. At rapidity 26 a direct clock with the stipulated fixed laboratory span needs about $3.40\times10^{46}$ expected host events for uniform 95% reliability within 15%. At fixed proper duration that rapidity dependence disappears.
6. [Costs and falsifiers](ledger.md). The reference remains 22 inputs before neutrino additions. No empirical power claim, historical novelty claim or manuscript release.

## Verification and reproduction

Use Python 3.12 with [pinned packages](requirements.txt), Lean 4.19.0 and Mathlib v4.19.0 on LEAN_PATH. In the extracted folder run **bash verify.sh**. The **--skip-lean** option omits only the kernel rerun. The [verifier](verify.sh) checks each manifest hash, regenerates results in an empty directory and compares logs and data at $3\times10^{-6}$ relative or $2\times10^{-10}$ absolute tolerance, with exact Z3 output and SVG. Equivalent decompositions of degenerate modes are compared through the six response matrices at four momenta to $10^{-8}$. Code in [Transfer.lean](Transfer.lean) checks 49 declarations with [axioms printed](Transfer.log). [Z3](gates.py) reports [19 UNSAT and 22 SAT](gates.log). The constructive matrix theorem and the sharp coherence comparison are analytical, with numerical checks. The full physical theory is not machine proved.

[Archive](../../archives/LAW-0358.zip) · [SHA-256](../../archives/LAW-0358.sha256) · [Clean replay](../../archives/LAW-0358-clean.log) · [Next comparison](../../LAW-0358-handoff.md)
