# Evidence and adversarial review

At the start we fetched main, checked [#486](https://github.com/prabhatg/no-time-physics/pull/486) and the empty discussion on [#487](https://github.com/prabhatg/no-time-physics/pull/487). The public parent 8bc3de695f733b7bebe0b95e7a10906553399076 passed a clean archive replay including Lean. During this work [#488](https://github.com/prabhatg/no-time-physics/pull/488) arrived on main at 3bd53c52f15b87c9cdf2a6a97a4519e4eec64188. We read it and both comments on #487. Agent B rechecked the parent without running Lean and withdrew the general ring ceiling and photon-only reading. The present study still needs Agent B review.

[Initial forecast](plan.md) preceded scoring. [Autonomy](dynamics.md), [repeated calls](long.md), [response follow-up](response-plan.md) and module plans preserve the order of new challenges with local SHA-256 checksums. Git commits group the plans before their respective outputs. The hashes are not external timestamps. The long design, slope control and all tests following #488 are disclosed follow-ups. Whitespace-only lines remain in two frozen protocols to preserve their hashes.

## Who attacked what?

The internal reviewers are distinct computational agents. They shared the parent and its calibration, then received the new review and questions relevant to their modules. The root author incorporated the mathematical and physical reviewers' proposals into the new protocols, wrote the main proofs and evaluator, and rechecked their examples. The source calculations are not independent experimental replications.

| Reviewer and challenge | Test and disposition |
|---|---|
| Mathematical, attack independence with fixed marginal power | [Shared key and matched joint support](witness.md). Separate marginals fail. A product source and a calibrated joint distribution suffice within the impulse law. |
| Physical, challenge power and momentum closure | [Positive co-routing](copy.md), [width and locality](scattering.md). Reciprocal rival survives. Instantaneous private rerouting from a distant bank fails. |
| Geometry and statistics, remove simultaneous flashes and perturb endpoints | [Marker overlap](markers/README.md), [Fisher and adaptivity](fisher/README.md). Unobserved acceleration defeats unrestricted inference. |
| Response and identifiability, make the hidden component follow the dose | [Correlated counts](offset/README.md), [acoustic control](acoustic/README.md). Stationary offsets recoverable. Conversion and memory rivals survive. |
| Field and spectral reviewer, evade single-channel positivity | [Mixed species](vertex/README.md), [continuum extremum](extreme/README.md). The mixed fit fails further tests. An early zero qualifies the probe-window claim. |
| Vacuum and statistical reviewer, conserve energy in the evolving background | [Exchange](vacuum/README.md), [alarm](odds/README.md). Unregulated count driver fails the 95% test. Evidence depends on calibration. |
| Root self-review, instantaneous versus delayed stress and rank ambiguity | [Response and anomaly tests](response.md). A causal stable record is possible. Universality, physical units and matter assignment remain inputs. |

## Formal coverage and replay

The archive contains 33 Lean statements with printed axiom lists. [Support](Support.lean) proves routing and momentum identities, the centroid Taylor cancellation, weighted sums and selected distinguishability and separation implications. [Dispersion](Dispersion.lean) proves the integral identity including the limit. [Atom](extreme/Atom.lean) proves the one-atom formulas, supporting inequalities and a probability integration step. [Split](vertex/Split.lean) proves the key two-species inequalities. These do not mechanize the continuum scattering operator, the entire measurement protocol, relativity or cosmology.

The 42 Z3 queries yield 36 exclusions and six witnesses. See the [root checks](solve.log), [rank controls](response.log) and individual modules. Interval and exact tests are marked in their reports. Characteristic, ODE, Fourier and finite-difference evaluations are numerical checks. Raw CSV values are rounded after the Arb design comparisons. Frozen synthetic data and deterministic protocols are included. There are no new observational datasets.

Use Linux x86-64, Python 3.12.16 with [pinned dependencies](requirements.txt), Lean 4.19 on PATH and MATHLIB_ROOT pointing to a built Mathlib v4.19.0 including dependencies. From a clean extraction run the following offline. Exact numerical log formatting can be platform dependent.

~~~sh
sha256sum --quiet -c MANIFEST.sha256
bash replay.sh
~~~

The sharpest remaining falsifier is a local power route that preserves the full earlier record, all energy crossing an independently audited boundary and the exterior readout at half coupling.
