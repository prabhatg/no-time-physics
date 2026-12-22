|Sector|Movement and test that could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. Compare a Planck-suppressed mass with the gap needed to restore a second light state.|Inertial clock|Reduced Planck length|
|Vacuum and cosmology|Moved. Predicted mass sums differ by two orders of magnitude. Check the cosmology prior before using its limit.|Expansion model|BAO ruler|
|Dark matter|Control. Look for a new stable odd particle after matching. None added.|Lifetime standard|No halo fit|
|Clocks|Control. Rescale the oscillation phase clock. A common rescaling cannot fix the dimensionless mixing bound.|Calibrated energy|Surveyed baseline|
|Distance|Control. Test the same reactor frequency at unequal baselines. The splitting estimate needs an external ruler.|Detector livetime|Reactor geometry|
|QFT|Moved. A right-handed projector permits local matching. Its Goldstone amplitude tests extrapolation to unification.|Lorentzian evolution|Local EFT|
|Gauge and charge|Moved. Exchange spectra and threshold corrections separately. A full-rank neutral Majorana term removes the charge shift.|Lab calibration|Matching scales|
|Particles and masses|Moved. A paired flavor vertex predicts the suppression but fails the reactor and second-mass tests.|Mass standard|Baseline|
|Quantum measurement|Moved. A reflection matches the projected signal and fails the resolved angle.|Event windows|Near and far detectors|
|Statistical mechanics|Moved. Compare normalized priors and test whether exact heavy degeneracy supports a hierarchical thermal origin.|Expansion and washout|Thermal volume|
|Strong and nuclear|Control. Recompute the charged-pion proton channel with fitted CKM. Vary the nuclear conversion for double beta decay.|Exposure|Lattice and nuclei|

# LAW-0409 · Can two charged-lepton couplings make a neutrino mass?

**The proposed interaction gets one mass close and fails the pattern.** At the LAW-0408 intermediate scale, using a pair of charged-lepton couplings for each neutrino gives a 105 MeV largest Dirac mass and a median light-mass sum of 50.45 meV. It puts too much of that mass in one electron-like state. The reactor signal stays at least a factor 65 below even the low corner of the five-error data rectangle at the central common-stiffness scale. Arbitrary phases do not help. The higher reference scale fares worse.

[Public freeze](https://github.com/prabhatg/no-time-physics/commit/f904e5e2bbe3f94802bb20b9d3aea8ffdb3fc64a) · [Previous work and replays](prior.md) · [Equations and gates](model.md) · [Bounds, evidence and power](score.md) · [Decision and next test](register.md) · [Agent B brief](../../LAW-0409-handoff.md)

![Reactor product intervals, analytic upper limits and the data rectangle](results.svg)

## What the test buys

* **Proposal.** Each neutral family couples through the antisymmetric pair of the other two charged families. Normalize to the strongest charged channel. This adds one matching rule to the earlier effective theory. It supplies a specific operator, its normalization and alignment. No symmetry of Spin(10) forces that choice.
* **Prior work corrected.** The reference calculation contains two complex bidoublets. The 0408 calculation contains one real bidoublet and includes broken-vector matching. Holding everything else fixed, the entire frozen range of common scalar stiffness changes the intermediate scale by only about ±1.6%. Both scales are tested.
* **What survives.** The gauge-only proton prediction survives conditionally. The renormalizable one-real-bidoublet interpretation already fails charged matching. A local effective description passes the specified numerical gates with saturated charged Yukawas. Its continuation to the upper scale needs additional physics or a demonstration of cancellations.
* **What fails.** [Daya Bay](https://arxiv.org/abs/2211.14988) strongly favors freeing the overall strength on one compressed observable. An independent, exploratory determinant argument then rules out even that rescaling for equal heavy masses and the observed mixing pattern. Rotating the Dirac matrix evades the flavor bound. The two observed splittings still require the two lightest heavy masses to have geometric mean below **5.55 million GeV** at unit strength under the stated running allowances.
* **What remains open.** A hierarchical heavy matrix can invert the seesaw and reproduce the data by construction. A successful theory must generate that hierarchy and independently predict an observable. No new number enters the portfolio. The data give no advantage for emergent time or distance over a fundamental metric carrying the same dynamics.

## Verification and challenge record

|Challenge|Disposition|
|---|---|
|Does the older μ–τ solution already do this?|[Partial 0097 replay](history.log) recovers its calibrated electron probabilities. It used a torus overlap and the strong-feedback extension failed in 0099.|
|Can arbitrary complex phases save the literal aligned seesaw?|An independent reviewer supplied a determinant test for the original charged-proportional idea in [bound409.md](bound409.md). That control never passes the strict charged gate. Its auxiliary arithmetic is separate from the 0409 contest.|
|Is the matching gauge covariant and perturbatively complete?|A second reviewer derived the [one-bidoublet obstruction](sym409.md) and challenged the [physical extrapolation](physical409.md). Only local covariance and the inherited running benchmark survive.|
|Can the rival match the scalar statistic?|The first reviewer received the public freeze and independently supplied a [rational bound and reflection](audit409.md). [Direct SVD](test.log) verifies it. The second reviewer supplied a [same-spectrum rotation](rival.log). Neither was given the numerical likelihood output to design their attacks.|
|Can a free common scale fit the rest?|The exploratory block bound in [score.md](score.md) leaves no equal-heavy solution on the physical small-angle branch. This is an analytical argument with exact scalar checks, open to independent Agent B audit.|

The two adversarial checks are within-session reviews, separate from the project's Agent B. The manuscript stays on hold.

## Reproduce

[Archive](../../archives/LAW-0409.zip) · [SHA-256](../../archives/LAW-0409.sha256) · [Manifest](MANIFEST.sha256) · [Clean replay](../../archives/LAW-0409-clean.log) · [Workflow](../../../../.github/workflows/law-0409-check.yml)

From the archives directory check `sha256sum -c LAW-0409.sha256`, extract the zip in an empty directory, enter LAW-0409 and run `bash verify.sh` with Python 3.12, [these packages](requirements.txt), Lean and Mathlib 4.19.0 on the search path. The optional --skip-lean flag runs the numerical and solver checks only. [Comparator](compare.py) accepts relative drift 2×10⁻⁶ or absolute 2×10⁻¹³ for four floating-point logs. Other logs and SVG must match. The [Lean file](Work.lean) covers eight scalar statements. The operator norm inequalities, flavor construction and physics interpretation are analytical. No theorem prover establishes a UV completion.
