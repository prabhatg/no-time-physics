# Reproduction and scope

The parent [#506](https://github.com/prabhatg/no-time-physics/pull/506) is 72340e7145dfe4b9c235f6dce47b623aa3a6e8ec. The remote tree dbe2b5468bb5253a75b45191d948a44485661f0b matches the three local commits' final tree. [#504](https://github.com/prabhatg/no-time-physics/pull/504) was latest when work began. The [first protocol](plan.md) precedes this study's scoring. B's [report-only #505](https://github.com/prabhatg/no-time-physics/pull/505) motivated [the plane test](added.md). [The dense extension](obstruction.md) followed the numerical core test. B then [replayed the parent in #507](https://github.com/prabhatg/no-time-physics/pull/507) without a genuine Lean compilation and confirmed the fold. The [trajectory and cosmology follow-up](solar.md) addresses that review. The present study compiles Lean directly. No Agent B verdict on LAW-0236 is implied.

## Independent challenges

| Reviewer or calculation | Objection and outcome |
|---|---|
| Central mathematical reviewer | Reconstructed the pullback, vector square and metric shifts independently from the same parent. The Jacobi term is essential. Coincident characteristic roots do not require dividing by a null kernel. Physical finite-frequency separation remains open. |
| Same reviewer, after seeing the dilute proposal | Verified the cubic response, supplied the sharper angular lower bound and unequal-link test, and identified cancellation on an infinite chord. [Finite paths](response.log) retain an endpoint signal. |
| Independent exterior calculation | [Einstein exchange and radial Jacobian](tide/README.md) challenge the first fixed-background tide. A determinant bracket establishes growth for a finite load. An initial interval tuple-index error failed the bracket and was corrected. A subsequent hand check confirmed the core signs and the singular-vector tuning argument. The core code shares routines with this calculation. |
| Independent visible-record test | [Local inversion](bridge/README.md) removes the need for a hidden channel using two standards. A second potential and a dilute ambiguity limit identification. The initial wide interval overlapped, followed by subdivision. |
| Independent cosmology test | [Extended ADM calculation](cosmos/README.md) reuses the earlier scalar code. The old peak as a healthy control fails. Finite wave numbers disagree on the sign at one long-wave endpoint. Both tests are retained. |

Reviewers had access to the shared model and earlier experiments. The executable checks are deterministic. These are independent challenges with shared premises, not external peer review. The weak, large-load and short-wave limits are ordered as specified. A claimed physical exclusion would still need an accessible local cutoff, boundary data, source model and uncertainty bounds.

## What is checked

* [Lean 4.19.0](Central.lean) and Mathlib v4.19.0 check 23 real algebra identities and implications. [Axioms](Central.log) contain no sorryAx. The variations, integration by parts, gauge choices, continuity and interpretation are analytical arguments.
* Z3 4.15.4 checks 20 distinct queries, 16 unsat and 4 sat. [Family](family.log), [inherited scale proof](scale.log), [pole](tide/pole.log) and [inversion](bridge/local.log) record the outcomes. The dense script imports the pole check and repeats three queries. These are counted once. The satisfiable controls concern the specified algebraic relaxations.
* [SymPy](jacobi.log) checks the Einstein component expressions, Jacobi contractions and partial derivatives. [Arb](dense.log) encloses signs for the two different T=10 backgrounds. The high-frequency sign brackets in cosmology and the stellar profile are numerical. The [figure](figure.py) reads core.log and tide/tide.log. A preliminary integer-array exponent error and a plot column error were fixed before scoring the displayed tables. No claim rests on a failed output.
* [Response](response.py) uses dimensionless forward sensitivities, numerical quadrature and illustrative SI conversions. Sources and comparison limits appear in the topical reports. No solar, laboratory or survey likelihood has been fitted.

## Clean reproduction

Use Python 3.12.16 with [these packages](requirements.txt), Bash, coreutils, diff and unzip. Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout with dependencies. In campaign/agent-a/archives run

    sha256sum -c LAW-0236.sha256
    dest=$(mktemp -d)
    unzip -q LAW-0236.zip -d "$dest"
    cd "$dest/LAW-0236"
    bash replay.sh

Option --skip-lean performs a partial replay. [The script](replay.sh) verifies all hashes, protocol files, generated tables, logs and figure. Exact text comparison assumes the recorded numerical environment and may be platform sensitive. Cross-study references resolve in the repository. All executable study inputs are in the ZIP apart from the software dependencies.
