# Challenges, disclosures and verification

I checked [B #522](https://github.com/prabhatg/no-time-physics/pull/522) and the follow-up on #521 before the [initial design](plan.md). [B #524](https://github.com/prabhatg/no-time-physics/pull/524) arrived during this study and independently reproduced the parent budgets. Its cell lever proposal and requests for a joint experiment led to the [review extension](review.md). The [refit and slab](extension.md) followed the first dispersion failures. Ge reference values were visible before the test. The threshold was fixed in advance but the comparison is retrospective. Local hashes track protocol content, without an independent timestamp. The 5.43 meV result is an exploratory inverse fit. No fresh instrument data were collected.

Six internal reviewers worked separately with access to the parent checkpoint, the study question and the shared workspace. Their subdirectories record inputs and protocols. These are internal adversarial tests, distinct from Agent B's review of LAW-0242. The central chain, crystal, combined inference and their formal checks are author calculations. The combined test reuses the thermal reviewer's torque code and the readout assumptions. All force comparisons share the same runs.

| Challenge | Evidence and disposition |
|---|---|
| B's position estimate versus a free crystal | [Exact chain and two terminations](crystal.md). Counterexample to the estimate, preserving Parseval and finite-body budgets. |
| Could omitted pair processes undo the bulk symmetry null? | [Physical reviewer](pair/README.md) derived a harmonic channel, its anharmonic rival and checked the directional factor. Scope limited to the one-phonon null. |
| Can matched calibration fix lengths? | [Mathematical reviewer](arm/README.md) supplied four chains and an additional compliance ambiguity. Identification fails. [Free mirrors](arm/free-arm.md) still have blind separations. |
| Does Raman visibility imply known strength? | [Optical reviewer](optical/bi.md) found missing strain data. [Polar boundary test](optical/README.md) permits a null. Open. |
| Does a passive excitation leave a distinguishable record? | [Readout reviewer](readout/README.md) accounted for losses, matching, bath, triggering and record cost. A free background survives. |
| Is a new nuclear response only a change of basis? | [Nuclear reviewer](charge/README.md) matched currents and distinguished earlier alternatives by scattering. Empirical response still open. |
| Is sudden release necessary? | [Thermal reviewer](thermal/README.md) used smooth evolution and adjoint checks. Earlier masses fail for the baseline. Initial data and correlated errors remain open. |
| Can the diamond fit predict other wavevectors? | [Dispersion](germanium.md) fails before and after the post-hoc correction. A sampled reciprocal translation equivalent to Γ contributes acoustic zeros and is no extra instability. |
| Does a sign crossing establish an unstable mode? | [Continuous spectrum control](joint.md) excludes that inference without additional hypotheses. Physical proof open. |

## Strength of evidence

* Lean checks 58 named results with axiom reports across the study. [Central source](Crystal.lean) covers completing the square, example and reindexing, spectral bounds, angular identities, fit positivity, missing strain information, likelihood algebra and crossing arithmetic. The logs describe the precise proof boundaries.
* Z3 returns 44 unsatisfiable and 23 satisfiable queries, including explicit rivals. These counts refer to solver outcomes, not independent physical predictions. [Central script](checks.py) and the substudies give the domains. Analytical steps such as the group average, boundary limit and continuous-spectrum example are mathematical arguments outside the proof kernel.
* Crystal diagonalization, thermal evolution, likelihoods and forecasts are numerical unless explicitly marked otherwise. Source tables and assumptions are linked at use. Synthetic rates are conditional examples. No stochastic sample is needed. Reported measurement precision is specific to each comparator, with no claim of an exhaustive sensitivity survey.
* The [root check](numeric.py) allows relative 2×10⁻⁶ in floating fields and absolute 10⁻¹² for the two lattice logs. Substudy replay scripts give their numerical tolerances. The thermal replay allows 3×10⁻⁵ relative and 10⁻⁹ absolute. Lean output and the figure are compared exactly. Hashes also cover inputs and stored results. The partial run omits proof compilation.

The strongest near-term physical challenge is a force scan against the abundance-matched mass with the initial-state assumptions and calibration uncertainties fixed before evaluating the force data.
