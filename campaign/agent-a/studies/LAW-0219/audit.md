# Review, proof map and replay

At kickoff [#471](https://github.com/prabhatg/no-time-physics/pull/471) was the latest Agent B review and [#472](https://github.com/prabhatg/no-time-physics/pull/472) had no review comment. The parent 2366a9d2b4742f699054a4c0d103218fca203832 passed archive verification and clean replay. During work [Agent B #473](https://github.com/prabhatg/no-time-physics/blob/c6f50c97c3f39f96daf9c1c0d0b6f780b11de5fb/campaign/agent-b/handoff/review-pr472-2026-12-16.md) and the [PR comment](https://github.com/prabhatg/no-time-physics/pull/472#issuecomment-7778735557) arrived. B independently confirmed the parent counterexample, 7/3 boundary, covariance and corrected orbit weights by rederivation and [arithmetic checks](https://github.com/prabhatg/no-time-physics/tree/c6f50c97c3f39f96daf9c1c0d0b6f780b11de5fb/campaign/agent-b/drafts/review-2026-12-14/pr472). B's replay excluded Lean. Retain C₂=1/(8V), F=2C₀ and doubled affected earlier net weights. B has not verified this new checkpoint.

The [initial protocol](plan.md) was committed locally as d25f6107a before scoring and published with identical tree in [f78ebe1d](https://github.com/prabhatg/no-time-physics/commit/f78ebe1d44bb1db61a8770b504f1b451204b1fac). The [gain](extension.md), [frequency](response-plan.md), [short window](short-plan.md), [review response](review-plan.md), [spectral cut](cut-plan.md) and module extensions have separate hashes. They are exploratory and lack independent timestamps. The variable n in the report is the plan's number J of octaves. J(Q) always denotes the spectral function. The offset-octave assignment and aperture transfer are additional analytical checks.

## Independent internal challenges

Four internal reviewers had the checkout and prior studies. They worked separately from the central profile construction and from Agent B. Their objections and limits are retained.

| Challenge | Findings and disposition |
|---|---|
| [Path ratios](ratio/README.md) | Accepted finite fourth-step bound. Independent primitive residue sum and chamber volume recover C₀. The absolute noise lower bound uses calibrated ratio errors. |
| [Physical interaction](probe/README.md) | Replaced the first-site trigger with a closed current. Quadratic rival survives one reading. Two-field discrimination survives. Both elementary prescriptions fail minimal coupling. |
| [Records](records/README.md) | Grouped drift failed only the original clock gate, contrary to an initial test assertion. Added matched-baseline and moving controls. Selective loss remains a counterexample. |
| [Scale](scale/README.md) | A past cube estimates the old scale given its volume and a rate law. Exact cancellation of scale error on the second step uses unrestricted gain. Smaller surveys lack the same guarantee. |

## Proof boundaries

All nine files import Mathlib v4.19.0. The 64 theorem declarations compile without admissions.

| File | Count | Proved steps |
|---|---:|---|
| [Budget](Budget.lean) | 5 | Dyadic integration, summability, cross-bin cost and fixed-profile tail |
| [Chart](Chart.lean) | 9 | Coverage, Jacobian, definite integrals, grouped second moment and transverse geometry |
| [Layers](Layers.lean) | 5 | Cubic summability, tail, normalized superposition limit and null-ray constancy |
| [Signal](Signal.lean) | 6 | Laplace tail, short-window integral and gain and noise inequalities |
| [Flux](probe/Flux.lean) | 11 | Closed phases, area and angular reductions, contrast bounds |
| [Gate](ratio/Gate.lean) | 8 | Fourth-step integrals, widths, veto and resource bounds |
| [Overlap](records/Overlap.lean) | 8 | Pair intersection and separate ratio identities |
| [Motion](records/Motion.lean) | 5 | Motion, midpoint, speed and flag correction |
| [Reader](scale/Reader.lean) | 7 | Variation, launch bias, scale inference and memory |

A denotes analytical arguments outside Lean. These include the homogeneous-space reduction, invariant sheet measure, packing and cusp estimates, identifying the physical transfer, sums over paths, observation assumptions and concentration arguments. P denotes Lean proofs. C denotes Arb, Z3 or exact symbolic and integer calculations under their stated inputs. The 91-group input scripts are unchanged from LAW-0218. The photon-rival root enclosures are carried over from that certified study. N denotes numerical illustration, including the graph. There were no experimental trials or new draws of Haar lattices.

The first parent diff omitted the checksum line from its input. Repeating with the complete log matched. During proof development, a finite-set nonemptiness conversion, a Jacobian multiplier and positivity premises required correction. The Tannery module was absent from the initial build and was compiled from the pinned Mathlib sources. The module reports retain intermediate failed bounds and implementation issues. No universal general-ergodic theorem, order-only finite local register or absolute physical clock is certified.

## Reproduction

Use Linux x86-64, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 on PATH and an initialized [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with compiled imports, including Mathlib.Analysis.Normed.Group.Tannery. Set MATHLIB_ROOT to its absolute checkout. From campaign/agent-a/archives in a clean Python environment run

    sha256sum -c LAW-0219.sha256
    d=$(mktemp -d)
    unzip -q LAW-0219.zip -d "$d"
    python -m pip install -r "$d/LAW-0219/requirements.txt"
    bash "$d/LAW-0219/replay.sh"

The [driver](replay.sh) verifies hashes before and after, compiles all nine files and compares generated proof logs, controls, certificates and chart. It uses no network after setup. Exact text can depend on the pinned versions and platform. Historical links resolve in the repository.

[ZIP](../../archives/LAW-0219.zip) · [Digest](../../archives/LAW-0219.sha256) · [Clean output](../../archives/LAW-0219-clean.log)
