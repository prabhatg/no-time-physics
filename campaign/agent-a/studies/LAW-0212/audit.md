# Audit and clean reproduction

## Provenance

At kickoff the current Agent A line was [#458](https://github.com/prabhatg/no-time-physics/pull/458) at 8a8d2a744c47b47aa08f1427acc3674304544750. Main was 4452a4da with [Agent B #457](https://github.com/prabhatg/no-time-physics/pull/457) on the preceding LAW. Main's index lagged the stacked branch. Compared both parent indexes, SHA-256 e43c4f97918242b417087697ff8573833d71d35e368c5e6fd91d69e30a7d9235, manifest, extracted source and clean replay. The parent log includes the checksum command separately. Its remaining output matched byte for byte, including Lean.

[Agent B #459](https://github.com/prabhatg/no-time-physics/pull/459) arrived during work. Fetched main e7f08a483a625e40d14f7a459c280b3805d8118f and checked the review and supporting scripts. See [responses](review.md). External review of LAW-0212 is pending. No earlier result, manuscript or other branch was edited.

[Primary plan](plan.md) and seven generator files frozen in ebbd776c9255aa3776e6c44b53fdd88ce3252d10. The [mesh refinement and pole settings](refine.md), [fourth-order sign](uv-plan.md), [review response](review-plan.md) and module plans have scoped hashes. Only the initial forecast was committed separately. Later changes prompted by known scores are exploratory, including the general damping inequality, higher orders, spectral rescue, half-row coincidence and split chord. Physical measurements entering the collider discussion were public before this study.

## Challenge ledger

Five separate internal reviewers had the parent code, general question and their own tests. They were distinct from the external GitHub reviewer. Shared inputs are not independent replications of the generator.

| Challenge | Check, disposition and open issue |
|---|---|
| Mathematical reviewer | Derived the two phase limits by radial principal value, supplied the uniform shell bound, spectral rescue and weighted-domain check. Independently integrated both hard kernels, then checked the sign formula after seeing the proposed result. No uniqueness of the microscopic kernel. |
| Physical reviewer | [Virtual tensors](ward/README.md) fail when a frequency or ordering is omitted. The polarizability rival keeps the mixed subtraction. [LHC comparison](lhc/README.md) restricts explicit production classes. No inclusive likelihood or full real part. |
| Gravity reviewer | [Changed rows](gravity/README.md) refute an extension to arbitrary matter. [Joint bound](dual/README.md) certifies a narrow interval under the original rate assumptions. The exact ratio optimizer remains open. |
| Records reviewer | [Two-material estimator](records/README.md) fails common drift. A pairwise-indistinguishable detector changes triple counts and entropy. The old masks are fixed, with extra apparatus assumed. |
| Color reviewer | [Periodic modes](color/README.md) preclude a uniform support gap in the specified action. An extra orbital defeats a broader inference. The new triplet count depends on color assignment. |
| Mathematical reviewer follow-up | [Heavy loop](loop/README.md) determines a term in the local large-mass expansion and a fourth-charge-moment rival. The electron and fully filtered loops remain open. |

The first forward grid is inconclusive. Absolute pole discretization, static boosts, untreated gain drift and several gravity controls fail. Retained logs include them. Initial Lean compilation needed a noncomputable real definition, a corrected limit lemma and linter cleanup. No proof placeholder or extra axiom is used. No final solver timeout or unknown. Primitive integrals, continuity, variation of the metric, spectral matching, operator bounds, asymptotic arguments, Ward reductions and experimental interpretation beyond the named lemmas are analytical.

## Proof inventory

48 theorems in eight Lean files. Each uses Mathlib. Logs include axiom prints for selected main declarations. Python Z3 checks run separately without Mathlib, including 43 unsatisfiable and 10 satisfiable outcomes. These include constructed controls and model comparisons, not 53 independent experiments.

| File and namespace | Scope |
|---|---|
| [Match](Matching.lean) | mode, shell, impossible, source, pole, boost, pair, width, opposite, rescue. Real elastic sums, eigenvector, radial cancellation and bounds. |
| [Hard](High.lean) | projected, transfer, noRescue, required, loss, chord, higher, trunc, freedom. Scalar stability and series implications. |
| [Angle](Angles.lean) | base, cosine, correction. Reduced spin integrals. |
| [PhotonPair](ward/Ward.lean) | dirac, scalar, twoPoles, transverse, trace, mixed, lift. Ward and polarization algebra. |
| [Bang](dual/Dual.lean) | sharp, recover, waveLoss, chord. Attainment given a saturated feasible selector and loss bounds. |
| [Shift](gravity/Exchange.lean) | restore, meet, causal. Alternative allocation and crossing. |
| [Transfer](records/Transfer.lean) | exchange, unique, hidden, overlap, globalScale, pair, triple. Phase and pairwise information. |
| [Periodic](color/Periodic.lean) | axis, noResonance, positive, leakage, exceptions. Modular and spectral implications. |

## Replay

Linux x86-64, Python 3.12.16, [exact packages](requirements.txt), Z3 4.15.4, Lean 4.19.0 (6caaee842e94) on PATH and [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with its dependencies and compiled imports. The toolchain is external. Export MATHLIB_ROOT pointing to the initialized checkout. See [cache instructions](../LAW-0210/audit.md). From the archives directory in a clean Python environment run

```sh
sha256sum -c LAW-0212.sha256
d=$(mktemp -d)
unzip -q LAW-0212.zip -d "$d"
python -m pip install -r "$d/LAW-0212/requirements.txt"
bash "$d/LAW-0212/replay.sh"
```

The [driver](replay.sh) checks the manifest before and after, verifies scoped forecasts and compares all generated logs, shot rows and the figure byte for byte. Investigate any rounding or solver-output differences on another platform. The [clean log](../../archives/LAW-0212-clean.log) and archive checksum live outside the ZIP. Historical links refer to the checkout. Literature and experimental PDFs are linked, with relevant inputs recorded. Replay does not download them.
