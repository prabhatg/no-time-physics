# Adversarial ledger

## Agent B on 0143

I fetched [the review at af3eff0f](https://github.com/prabhatg/no-time-physics/tree/af3eff0f67fc2c85ab202bfd5c136e09581cc7d2/campaign/agent-b/drafts/review-2026-12-13/law-0143) in PR 313, kept the [two hashes](AgentB.sha256), ran the unmodified [script](k1_bicubic.py) in isolated mode and diffed against the supplied output. [Exact match](k1_bicubic.log). The earlier ZIP is preserved. The updated 0143 checkout also passed its own clean replay. [Corrections](../LAW-0143/errata.md)

1. **Resolved with a qualification.** The squared formula eliminates a shape variable. Report F(r) and S(r) at an independently fixed mass ratio. Common scale factors drop out. The two equal Chern entries need not specifically be 36. The explicit asymmetric control gives residual 99/1024 at 2. The changed cubic is only an algebraic example. [Independent projection](prior.py) · [Output](prior.log)
2. **Resolved.** The positive integral (24,60) matches the absolute radial pairing and reverses the tangent at 2. It misses F by 27/98 at 1. Line-index integrality alone gives no existence theorem. The sign identifies a projective direction at fixed r. Absolute Chern integers require an absolute coupling.
3. **Resolved.** Four distinct shifts count a generic nonaxial 5D case with nonzero cubic trace and mixing. Three remain for nonzero tide in the massless circle test. The interval has a different projection.
4. **Scope-limiting.** F and S are internal to the unstabilized model. Heavy final states can be inaccessible. Composition and clock tests also depend on material couplings, range, amplitude and source. A universal inference of heavy moduli is unwarranted. We supply no ordinary-matter map.

Agent B explicitly left 0143’s line count, high-dimensional coefficient matching, Ward argument, delay integral and Lean proofs outside their review. Replaying our calculations does not turn these into independent physical validations.

## Challenges to 0144

Four internal adversarial reviewers worked from shared context. These are independent calculation routes and proposed counterexamples within the project, distinct from external peer review.

| Challenge | Disposition |
|---|---|
| The quotient has four hidden divisor directions beyond the two inherited axes | **Resolved.** The geometry reviewer constructed the two-orbit realization. We integrated the cover independently and retained all 56 symmetric coefficients. |
| Same c and anomaly, different chirality | **Resolved against uniqueness.** The reviewer’s split-bundle test was strengthened by putting both primitive triples on the visible wall. The leading source stays fixed. Five quintic kernels test the stable same-algebra case. |
| Opposite chirality by taking the dual might only relabel the group | **Resolved.** The bundle reviewer challenged representations. Our counterexamples change the magnitude, and our intersection prediction concerns the six conjugates. We did not need a conjectural five-brane construction. |
| Warping and kinetic mixing matter | **Scope-limiting.** The reduction reviewer identified the shift in X. We checked it independently against the published connection contraction and found a zero of the full norm slope away from alignment. Unknown X can mimic the effect. |
| Laboratory constraints and circle assumptions | **Scope-limiting.** The prior-study reviewer reproduced the asymmetric Chern result and flagged the missing map to ordinary matter. |
| Do the project hypotheses select the bundle, three low-energy families, or a detector? | **Open.** The counterexamples locate this gap. Gravity and anomaly still permit different charged sectors. |

The [freeze](protocol.md) followed analytical planning. The signed off-axis norm, the location of its stationary point, the explicit split rival and the labeled ratio analysis are derived refinements. Five quintic rows were selected in planning. The reserve direction is a deterministic algebraic cross-check, without blind data. Exact script replay initially stopped on a missing freeze file after a sparse checkout. Restoring the tracked frozen files fixed it without changing the protocol. No unknown or timed-out formal cases were accepted. SymPy performs the geometric, symbolic differential and tensor calculations. Lean and Z3 check the reduced relationships, signs and countermodels. No kernel proof of compactification, stability, equivariant descent or experimental relevance is claimed.
