# Adversarial review and failures

## Agent B on PR 317

The [review sources](https://github.com/prabhatg/no-time-physics/tree/0104930b72441ad1e002fe0da41c6a54c18d98d5/campaign/agent-b/drafts/review-2026-12-13) are copied from PR 313, unchanged, alongside their expected outputs. [Hashes](AgentB.sha256). Running the three with Python isolated mode gives [exact 0141 arithmetic](i1_two_loop.diff), [exact crossing](i2_disk_crossing.diff) and [one 0142 difference](j1_branches.diff). The largest residual in an SO(2)-forbidden block changes from 5.55×10⁻¹⁷ to 1.86×10⁻¹⁶. Both are rounding-scale. The 10⁻¹⁴ replay allowance for this sole field was chosen **after** seeing the diff. Exact helicity exclusion and [symbolic projection](circle.log) decide the zero.

| Objection | Disposition and revision |
|---|---|
| 1:1:4 | **Resolved.** Nonzero linear mixing fixes the small-angle ratio. The finite-angle pattern constrains detuning. Our explicit rival matches even that and changes the trace. [Derivation](../LAW-0142/errata.md) |
| One branch advances | **Resolved locally, open in the UV.** Positive asymptotic delays survive at controlled large impact. Regge exchange is a string mechanism. The compactification does not imply an isolated spin-three particle or a specified tower mass. [Calculation](causality.md) |
| SO(3) obstruction | **Scope-limiting.** Exactly two values is a spectral ansatz. We drop it as a requirement for unification. A transverse circle gives the proposed SO(2) block including its normalization. |
| Hyper decoupling | **Resolved for the retained linear response.** Volume cancellation and the conditional Ward test agree. Bare hyper–GB breaks the result. Independent interactions outside this regime remain open. |
| SU(n) finite values | **Resolved as labeling.** Poles and rank scaling are the published comparisons. Finite parts remain reconstructions and the full USp vertex is provisional. |

## Independent internal reviews

Four parallel reviews of the candidate were performed here, separately from Agent B’s work. These are mathematical checks by agents sharing project context, with no outside experimental validation.

* Geometry reviewer compared auxiliary elimination with the on-shell tensor, checked the radion sign and found the momentum-dressed mass null. **Resolved** by fixing the charge labels, holonomy and momenta. The [charged test](circle.md) is exploratory and post-freeze.
* Matter reviewer challenged decoupling with a separate spin-intertwining construction and bounded large angles using focusing. **Scope-limiting.** Restrict to weak conversion and constant neutral hypers. Fermions and nonelastic propagation remain open.
* Spectrum reviewer checked the five Pauli basis projections, the axial collision and the scale-free inverse. **Resolved** by preserving the cubic-trace-zero exception and the two possible inverse branches above the monotonic interval. The Schur proof uses polynomial continuation, including singular intermediate inverses.
* Causality reviewer derived the localized-source control and hierarchy of scales. **Open.** The actual compactification scattering amplitude at high energy remains unknown here. A localized null source tests delay outside its core. It supplies no nonzero gauge background. The sourced gauge-flux problem from 0142 carries forward.

## Implementation audit

The algebraic design and some exploratory projections preceded the [freeze](protocol.md). No resubstitution of a blind empirical outcome is claimed. Initial software issues included an undecided symbolic matrix positivity flag (replaced by factored leading minors), a wrong square-free test (a simple polynomial can have a single multiplicity group), and a sign error in the assertion for the deliberately flipped column. Its original matrix entries were retained. In exploratory elimination a trial $3F(2+F)$ failed. The exact identity $3(x+y)^2=4D-(x-y)^2$ fixes the minus sign. An experimental Lean simplifier failed on polynomial expansion, replaced by explicit distributivity and integer arithmetic. All final obligations and CLI comparisons pass in the stated environment. No proof of the compactification or observation is encoded in those obligations.
