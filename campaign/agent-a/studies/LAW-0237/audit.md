# Verification and adversarial review

Parent [#508](https://github.com/prabhatg/no-time-physics/pull/508) at ac3e9589793bf5b22556b269cbcdc903a196424d. [#507](https://github.com/prabhatg/no-time-physics/pull/507) was the latest review when the [first plan](plan.md) was recorded. [Agent B #509](https://github.com/prabhatg/no-time-physics/pull/509) arrived during the study and added the heavy-mode challenge. At main 7ab8ba146650821bf029ac5fb23e5c8ad440d828 the linked handoff file was empty. The [review directory](https://github.com/prabhatg/no-time-physics/tree/7ab8ba146650821bf029ac5fb23e5c8ad440d828/campaign/agent-b/drafts/review-2026-12-14/pr508) and the #508 comment supply the review and requests. Agent B confirmed the parent with Lean skipped. This study uses a fresh Lean run. Agent B has yet to review these results.

## Challenges and revisions

| Challenge | Check, revision and remaining risk |
|---|---|
| Is the original obstruction independent of the lapse? | A separate mathematical reviewer recovered the limiting signs and a positive flat central example. The [expanding extension](added.md) and [certificate](exact.log) are exploratory. The first power-to-Bernstein bound on scaled G₁₁ was −.04078 ([log](initial.log)). Raising degrees by (10,2) gives positive coefficients. This was an inconclusive bound, not negative physical stiffness. |
| Can the homogeneous lapse itself suffice? | [Seed 237](explore.py) sampled 1.5 million asymmetric configurations in five batches. [One candidate](explore.log) passed the preliminary discriminant filter. This is a partial root search, without continuation, perturbation or cosmological viability. The positive exact family uses independent local lapse values. |
| Did the scalar residual omit matter or shift effects? | A separate [ADM evaluator](adm/README.md) reused earlier Einstein and matter terms, derived the general interaction Hessian and rejected the first sound map. Including J reduces the full-matrix error below 7.01×10⁻¹⁰ at q=10⁵m including two additional events. Arbitrary inhomogeneous normalization remains open. |
| Can a vacuum shift rescue the tide? | A separate [tilted calculation](exterior/README.md) found the trace restriction and finite radial pole. A reversed-sign control is retained. The compact extension shares its code. The initial upper bracket at w=10000 failed for the new surface. The replay checks this and extends to 10⁶. A broad interval Newton evaluation initially lost cancellation in 2W−J. Collecting the common Z term resolves it. The [profile design](exterior/profile.md) preceded the taper test after the exploratory shell. |
| Does one visible observer distinguish the lapse? | The independent [records calculation](records/README.md) supplied an exact equal-history rival plus a finite holdout. Calibration and choice of interaction limit observability. |
| Does the unit-strength lab limit apply? | A separate [laboratory calculation](lab/README.md) checked the figure against the printed table. A .003 integral tolerance failed. The discrepancy, revised tolerance, grid choices and conditional Fisher completions are recorded. Full torque covariance is open. |
| Can a heavy mode be produced? | A separate [condensate calculation](condensate/README.md) corrected an initial y bound and obtained a stronger expansion obstruction. The Einstein oscillator is a conditional control. Production is unresolved. |

Reviewers shared the parent and model definitions. The modules specify reuse and their own designs. These checks are internal independent calculations and self-checks. No independent observer or experimental apparatus was run.

## What the verification covers

* [Lean 4.19.0](Moving.lean) with Mathlib v4.19.0 checks 15 real identities or conditional implications. [Axiom output](Moving.log) uses the standard logical axioms only. The curvature derivation, interpretation of signs and integration of the rate gap are outside the kernel. The elimination lemma uses a unit reference lapse. The general lapse is checked by substitution.
* Z3 4.15.4 runs 37 queries, 25 unsatisfiable and 12 satisfiable. See [center](local.log), [tilt](exterior/tilt.log), [records](records/center.log), [matter](condensate/matter.log) and [laboratory](lab/lab.log). Satisfiable witnesses concern stated algebraic domains. They do not assert global solutions.
* SymPy verifies the [central algebra](local.py) and [positive box](exact.py) exactly. Arb enclosures concern the equations as written. The finite [profile](exterior/profile.log) includes sign checks on intervals and rounded plotting samples. The [figure](figure.py) connects sampled normalized determinants. The ADM, scale estimates, pilot search and laboratory interpolation are numerical.
* To reproduce the insufficient first certificate remove the line containing n+=10 in exact.py. The replay below compares the final certificate. Intermediate failures and plans are hashed.

## Clean replay

Use Python 3.12.16 with [pinned packages](requirements.txt), Bash, coreutils, diff and unzip. Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to an initialized Mathlib v4.19.0 checkout with built dependencies. From campaign/agent-a/archives run

    sha256sum -c LAW-0237.sha256
    dest=$(mktemp -d)
    unzip -q LAW-0237.zip -d "$dest"
    cd "$dest/LAW-0237"
    bash replay.sh

Use bash replay.sh --skip-lean for a partial replay. The [script](replay.sh) verifies the manifest and protocols and compares logs and figure byte for byte. Different numerical installations may print different last digits. Referenced studies are available in the repository. The executable tests require no network after dependency installation.
