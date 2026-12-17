# Review, formal boundaries and clean replay

The [parent #466](https://github.com/prabhatg/no-time-physics/pull/466) was fetched at 56c43b8edadd3a38cede969d4ffa454fd0b3be86. Its archive checksum and clean replay passed. [Agent B #465](https://github.com/prabhatg/no-time-physics/pull/465) was the latest review at kickoff. [Review #467](https://github.com/prabhatg/no-time-physics/blob/b1e75136c505ec48d795538265f3d6c2b43cca5d/campaign/agent-b/handoff/review-pr466-2026-12-16.md) arrived during this work. It corroborated the parent numbers without replaying Mathlib. It motivated the [positive local test](local-plan.md), [log comparison](logs/plan.md) and [loop test](loop/plan.md). No external endorsement of the current claims is implied.

The original [protocol](plan.md) was committed locally at ead25b2, published as 5de3af16c72cc094cdcffbc5de34b8c5677ad3a5 with the same tree. The [variance repair](stronger-plan.md), [local labels](extra-plan.md), [cone argument](cone-plan.md), [interference](interference-plan.md) and the individual challenge protocols have separate hashes. These document exploratory extensions without independent timestamps. All data are synthetic or calculated. The Poisson rows are a labeled subset of the prior published panel and keep their original scores.

## Independent internal challenges

Five reviewers worked in a shared checkout with the same parent evidence. Each had a separate assignment and replay. None supplied independent laboratory data.

| Challenge | Result and disposition |
|---|---|
| Mathematical reviewer on spacing, thinning and boosts | [Noise](noise/README.md) found divergent second-hop variance despite finite first-step variance. Revised exponents pass. The third count moment remains infinite. The first intensity guess is corrected there. |
| Physical reviewer on localized fields | [Probe](probe/README.md) ruled out agreement of all local insertions on one common integer lattice. A [memory channel](memory.md) evades the two-null test and fails a three-null test. |
| Apparatus reviewer on timing and geometry | [Records](records/README.md) identified infinite-past information and a finite phase-alignment failure. Missing hits can hide a factor of two. The fixed-orientation panel does not sample the full boost ensemble. |
| Mathematical reviewer on review 467 | [Band](logs/README.md) proves the equality case and finds a conditional two-log match. Independent exposure excludes the third identification. |
| Physical reviewer on the gauged line | [Loop](loop/README.md) finds unstable poles despite convergence of the nonforward diagnostic. The numerical contour test shares the parent contraction and regulator. |

The first numerical chain evaluator failed at m=3. Its [retained result](first.log), correction and independent Laplace target are described in [the calculation](signed.md). The artificial sign and branch schedules are allowed countermodels, with the target response built into them. No such fit is used to infer new matter masses.

## What the kernel checked

All 38 theorem declarations below use Mathlib v4.19.0. Logs print selected axiom dependencies. No admissions are used.

| Source | Count | Lean scope |
|---|---:|---|
| [Cone](Cone.lean) | 3 | Dominated radial limit, detector conversion and zero supported contribution |
| [Local](Local.lean) | 7 | Joint limit under scalar convergence, mass-integral domination, loss square and strict gap, mixing implication |
| [Transfer](Transfer.lean) | 5 | Endpoint integral transfer and all proper sign products |
| [Band](logs/Band.lean) | 4 | Sharp inequality, equality case and exact cubic band integrals |
| [Cusp](noise/Cusp.lean) | 6 | Geometry, moment exponents and threshold implications |
| [Probe](probe/Probe.lean) | 5 | Fringe, contrast, early support and rational-pair obstruction steps |
| [Lines](records/Lines.lean) | 4 | Integer null witness, defect, probability and metric lemmas |
| [Strip](loop/Strip.lean) | 4 | Charge, analytic region inequalities and signed response |

A Lean integral identity alone does not establish integrability of a physical point-process row. Disintegration into invariant sheets, point-process mixing and insertion, geometric packing and moment bounds, absolute path summation, turn-memory construction, Bessel transforms and physical contour interpretations include analytical arguments outside Lean. Arb and Acb enclose the formulas conditional on the stated series bounds. Z3 checks named finite and algebraic conditions. The seeded samples and loop quadrature are numerical.

## Reproduction

Tested on Linux x86-64 with Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 and compiled [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0). Put lean on PATH and set MATHLIB_ROOT to the absolute initialized checkout. From campaign/agent-a/archives in a clean Python environment run

    sha256sum -c LAW-0216.sha256
    d=$(mktemp -d)
    unzip -q LAW-0216.zip -d "$d"
    python -m pip install -r "$d/LAW-0216/requirements.txt"
    bash "$d/LAW-0216/replay.sh"

[Driver](replay.sh) · [Archive](../../archives/LAW-0216.zip) · [Checksum](../../archives/LAW-0216.sha256) · [Clean output](../../archives/LAW-0216-clean.log)

The driver runs without network after setup. It checks the manifest before and after and compares generated scores, panels, proof logs and the figure. Historical links resolve in the repository. Numerical text can depend on BLAS, rounding and versions.
