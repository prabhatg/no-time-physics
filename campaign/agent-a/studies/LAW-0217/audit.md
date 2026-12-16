# Review, evidence and replay

The [parent #468](https://github.com/prabhatg/no-time-physics/pull/468) at 3d2476808a2b269f483a5f4dc6f48a34e3a29866 passed a clean local replay. At kickoff the latest review was [#467](https://github.com/prabhatg/no-time-physics/pull/467). Agent B's [#469 review of LAW-0216](https://github.com/prabhatg/no-time-physics/blob/b5e49c4447501f3eec102726246c935ba059433f/campaign/agent-b/handoff/review-pr468-2026-12-16.md) and comment arrived during this study. B confirmed the parent's independent numbers but could not replay Mathlib. The [late protocol](review-plan.md) adds B's dichotomy, Poisson centers and extended memory. B has not reviewed these new calculations.

The [original protocol](plan.md) was locally committed as 5469ef3 before scoring and published with the same tree as 387552a9d09d8839794865db125c8ed076e4f337. The [open chart](extension.md), [mass](mass-plan.md), [spectrum](spectrum-plan.md), [absolute calibration](intensity-plan.md), [rate](scale-plan.md) and individual challenges have separate hashes. These exploratory extensions do not have independently timestamped registrations. No experimental observations were collected.

## Independent internal challenges

Five internal reviewers shared the candidate, checkout and earlier studies. Their arguments cross-check different failure modes. They are separate from Agent B.

| Assignment | Finding and disposition |
|---|---|
| [Count tails](cusp/README.md) | A balanced rank-two cusp forces infinite third moment. Accepted. Finite ordinary variance and bounded saturated degree survive. |
| [Covariance](covariance/README.md) | Adding an isolated positive cone to the Poisson baseline is impossible. Compensated covariances pass, but no process follows from those pair data alone. |
| [Order reader](reader/README.md) | Nearest arrows can differ from saturated arrows. Accepted and normalized separately. A finite classifier remains open. |
| [Path geometry](turn/README.md) | Continuity of one ratio is insufficient. Accepted finite gates and a fourth-step obstruction. Wider height bands defeat one finite gate. |
| [Measurement](records/README.md) | Common thinning preserves sixth powers, a setting veto defeats them. Infinite factorial noise requires bounded flags or separate calibration. Accepted. |

The arithmetic calibration, envelope, Poisson-center rejection, conditional fourth-lift normalization and raw spectral argument are lead-author extensions with self-checks. The third-step orbit density especially needs independent verification. The comparison of gravity and QFT assumes continuum targets and linear responses. Theory construction and tests use the same units. The retained power laws were chosen to expose sensitivity, with no evidence that they occur in nature.

## Formal scope

The following **56** theorem declarations in 11 files use Lean and Mathlib v4.19.0. Logs print selected axiom dependencies. No admissions. The first local attempt to import Haar.Unique lacked a compiled module. The missing dependencies were built from the same Mathlib source. Two unsimplified integer expressions in the bin proof were made explicit before the successful replay.

| Source | Number | Proved steps |
|---|---:|---|
| [Partners](Partners.lean) | 5 | Wandering bins, boost maxima, dichotomy, countable support exclusion and uniqueness on the transitive group chart |
| [Edge](Edge.lean) | 6 | Pairing, translations, height integrals and repeat constraints |
| [Rare](Rare.lean) | 6 | Packing inequalities, vanishing tail integral, integrated noise bound and limiting contradiction |
| [Massive](Massive.lean) | 4 | Channel, third-moment limit, moment lower bound and gap inequality |
| [Envelope](Envelope.lean) | 2 | Exponential obstruction and finite absolute cost |
| [Spectrum](Spectrum.lean) | 2 | Offsite dominated limit and spectral contradiction |
| [Moments](cusp/Moments.lean) | 8 | Cusp exponents, series, degree and scaling inequalities |
| [Cov](covariance/Cov.lean) | 7 | Covariance integrals, screening limit, moment and positivity implications |
| [Lift](reader/Lift.lean) | 6 | Nearest-lift inequalities, null witnesses and extension contradiction |
| [Tiny](records/Tiny.lean) | 5 | Subgap geometry, diamond integrals and efficiency cancellation |
| [Turn](turn/Turn.lean) | 5 | Three- and four-hop gates, cancellation and contamination bound |

A means analytical reasoning outside Lean throughout this study. In particular the Palm and Haar reductions, arithmetic sums, orbit geometry, cusp volume estimates, physical response substitutions, angular integrals and noise occupancy estimate require the written arguments. P marks proved steps. C covers Arb/Acb enclosures, Z3 and exact arithmetic on the stated formulas. N covers simulated conditional label counts and numerical evaluations. The graph illustrates the explicit bound using rounded constants. Scripts under the challenge directories have their own logs. The tower inputs in rows.py, scan.py and magnetic.py retain the historical interval conventions and constants. They do not constitute new particle data.

## Reproduce

Linux x86-64, Python 3.12.16, [pinned requirements](requirements.txt), Lean 4.19.0 on PATH and a compiled [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) including MeasureTheory.Measure.Haar.Unique. Set MATHLIB_ROOT to its absolute initialized checkout. In a clean Python environment from campaign/agent-a/archives run

    sha256sum -c LAW-0217.sha256
    d=$(mktemp -d)
    unzip -q LAW-0217.zip -d "$d"
    python -m pip install -r "$d/LAW-0217/requirements.txt"
    bash "$d/LAW-0217/replay.sh"

[Driver](replay.sh) · [Archive](../../archives/LAW-0217.zip) · [Digest](../../archives/LAW-0217.sha256) · [Output](../../archives/LAW-0217-clean.log)

The driver needs no network after setup. It checks hashes before and after and compares generated proof logs, arithmetic, solver output, synthetic results and chart. Historical references resolve in the repository. Exact text can depend on software versions and floating-point environment.
