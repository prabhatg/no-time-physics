# Review, evidence classes and replay

The parent [LAW-0219 PR #474](https://github.com/prabhatg/no-time-physics/pull/474) at 6c82214ba49fc60656334b335656d7e5ddee4842 passed archive verification and replay before the new comparison. The most recent Agent B review at kickoff was [#473 on LAW-0218](https://github.com/prabhatg/no-time-physics/blob/c6f50c97c3f39f96daf9c1c0d0b6f780b11de5fb/campaign/agent-b/handoff/review-pr472-2026-12-16.md) with [supporting checks](https://github.com/prabhatg/no-time-physics/tree/c6f50c97c3f39f96daf9c1c0d0b6f780b11de5fb/campaign/agent-b/drafts/review-2026-12-14/pr472). Rechecks during calculations still showed that review and no review comment on #474. Agent B has not verified this work. Preserve C₂=1/(8V), F=2C₀ and corrected earlier weights. The [marked-process test](marks/README.md) extends the correlated case. The [hybrid](field.md) changes the path observable, leaving the general repeated-null challenge open.

The [primary plan](plan.md) and [inputs](freeze.sha256) were committed locally as fb188e51e before scoring, with the same tree in [9241068f](https://github.com/prabhatg/no-time-physics/commit/9241068fa67e91e5d060e0bb7ed04e05a208f628). The first contrast and the predicted cone term are primary. The [edge](edge-plan.md), [holdout](contrast-plan.md), [transform](resum-plan.md), [smooth](smooth-plan.md), [mixed process](hybrid-plan.md) and reviewer tests have separate hashes. These are exploratory follow-ups without independent timestamps. In particular b=20 was chosen after the two-field calculation. The interval inputs for the 91 groups, tower conventions and [parent spectral measure](../LAW-0218/spectrum/README.md) are inherited. No empirical or randomized trial, tuned seed or physical unit conversion enters this checkpoint.

## Independent internal challenges

Five internal reviewers worked on separate problems with access to the project, independently of Agent B. The cover reviewer also audited shared events. Their forecasts, checks, logs and limitations accompany the results.

| Test | What survived and what failed |
|---|---|
| [Landau projections](landau/README.md) | Finite-support sign gap. A negative ideal matched transform excludes an unsubtracted positive-energy representation. Truncation alone cannot do so. This challenge motivated the all-level calculation |
| [Stress](stress/README.md) | The determinant trace has a positive field difference under fixed replica weights. Varying those weights and compensating the source gives a counterexample to uniqueness |
| [Marked sites](marks/README.md) | Packing offsets unbounded triple enhancements for one and two congruence marks. A universal claim would exceed the evidence |
| [Covers](labels/README.md) | A nearest-neighbor calibration works with an extra squared chord. An independent interval pilot becomes prohibitively expensive |
| [Counts](records/README.md) | No shifts needed. The initial static loss bound .05585 missed .05, then cancellation of the shared factor certified .04308 for the same estimator. The visibility rival remains |
| [Shared points](hybrid/README.md) | Reusing one Poisson process preserves the specified mean and finite noise on bounded windows. Bulk relaunch fails. This invalidates a universal-source interpretation |

## Proof boundary

P means proved in Lean for the displayed hypotheses. C means certified using Arb enclosures, exact algebra or Z3. A labels analytical deductions outside Lean to prevent conflating an argument with a machine proof. Rounded table values are summaries of the referenced enclosures or formulas. The physical identifications are hypotheses. No claim of empirical confirmation is made.

| File | Theorem count | Scope |
|---|---:|---|
| [Cone](Cone.lean) | 9 | Characteristic integral, split moment, transport reduction, series recurrence, gauge endpoint and ring identity |
| [Modes](Modes.lean) | 11 | Log comparisons on intervals by differentiation, reflection, contraction and iteration |
| [Repair](Repair.lean) | 5 | Bessel coefficients, cancellation, improper exponential integral, limit comparison with finite bounds assumed, Poisson second moment |
| [Shared](hybrid/Shared.lean) | 6 | Volume, overlap and variance reductions |
| [Covers](labels/Covers.lean) | 8 | Nearest and blocking estimates, gains, leakage and moment bounds |
| [Landau](landau/Landau.lean) | 7 | Mode integral reduction, limit, weak field and spectral signs |
| [Marks](marks/Marks.lean) | 10 | Divisibility, packing and retention estimates |
| [Interval](records/Interval.lean) | 11 | Volume, arm, speed, variation, loss coupling and conformal form |
| [Trace](stress/Trace.lean) | 9 | Trace identities, coefficient comparisons, integral and reweighting reductions |

The 76 declarations compile without admissions. The wave operator distribution identities, compact convergence, stochastic and geometric disintegrations, spectral projections, integral substitutions, stress interpretation and physical preparation assumptions remain outside Lean. Z3 checks reduced constraints. Arb verifies finite boxes using the analytical remainders. The interval recurrence and the independent Landau probe check different observables. Identical agreement of two calculations using the same spectral inputs cannot validate those inputs.

## Reproduce

The standalone [ZIP](../../archives/LAW-0220.zip), [checksum](../../archives/LAW-0220.sha256) and [clean output](../../archives/LAW-0220-clean.log) accompany the [file manifest](MANIFEST.sha256). Run from campaign/agent-a/archives with GNU utilities, Bash, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 and an initialized Mathlib v4.19.0 checkout. Set MATHLIB_ROOT to that checkout and put the matching lean executable on PATH. Historical Markdown links resolve in the repository.

```bash
set -euo pipefail
sha256sum -c LAW-0220.sha256
d=$(mktemp -d)
unzip -q LAW-0220.zip -d "$d"
bash "$d/LAW-0220/replay.sh"
```

[Replay](replay.sh) verifies hashes before and after, recompiles the Lean files, reruns the Python checks and compares the outputs and regenerated [figure](figure.svg) byte for byte. The replay checks reproducibility and leaves the analytical steps open to independent inspection.
