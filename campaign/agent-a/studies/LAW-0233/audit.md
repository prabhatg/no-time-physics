# Verification, revisions and replay

The [parent #499](https://github.com/prabhatg/no-time-physics/pull/499) was fetched at ba63aba1139728167f9570873ced1e5cddc9aeef and replayed with Lean. [#498](https://github.com/prabhatg/no-time-physics/pull/498) was latest at the first review check. [Agent B #500](https://github.com/prabhatg/no-time-physics/pull/500) arrived during the study. Its [review of the parent](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/handoff/review-pr499-2026-12-16.md) prompted a separate composition, observability, replay and interval tests. It does not review LAW-0233 itself. The [design](plan.md) preceded scoring. [Corrections and additions](review.md), peak search, exact sign boundaries and phase-space test are exploratory. Protocol hashes are local integrity checks. All generated data are theoretical or synthetic.

Five independent computational challenges used the parent and shared model parameters. The epoch and thermal calculations also used B's requests and reused the homogeneous equations. They are independent tests of the interpretation, not independent derivations of the full action.

| Challenge | Outcome |
|---|---|
| [Tensor and vector](vector/README.md) | The transverse signs hold. A single cone fails. Finite frequency can obscure principal differences. |
| [Matter](matter/README.md) | Extra relative radiation perturbations can be unstable at identical background and linear stress. Restrict the sign claim to the stated matter. |
| [Records](order/README.md) | Count-based lag and overlap fail differently. The faster hub mode and slower hidden mode both present access problems. |
| [Epochs](epochs/README.md) | Local calibration can cancel a rate shift. A substantial trace can coexist with unacceptable abundance. |
| [Thermal](thermal/README.md) | Calibrated threshold and free-fluid rivals reduce or erase the claimed statistical distinction. |
| Self-review | Restored a missing lapse-volume product. Freezing the background before integration by parts gives a false negative kinetic sign. The intermediate velocity reduction needs factors y and n, retained in [kinetic.py](kinetic.py). The phase-space test limits the interpretation of the first pole. |

### Scope

* [Lean 4.19.0](Star.lean) checks 14 statements, including the flat Einstein and link forms, masses, vector and scalar identities, positive pivots, regular linear solution, slope and equal-record implications. [Axiom log](Star.log) contains no sorryAx. The differential geometry, constraint derivation, assumptions about radiation and links, and physical predictions remain outside the kernel.
* Z3 checks 28 problems with 17 unsat and 11 sat. See [core](checks.log), [vector](vector/study.log), [matter](matter/check.log) and [order](order/cones.log). These are exact algebraic tests and counterexamples on their stated domains.
* [Arb](certificate.md) encloses continuous sign ranges conditional on the reduced formulas. SymPy and multiprecision evaluations test intermediate reductions. [63 grid probes](scan.log), [principal limits](limit.log), [momentum crossing](phase.log), detection budgets and statistical comparisons are numerical. No cosmological data were fitted.

### Reproduction

Use Python 3.12.16 with [packages](requirements.txt), Bash, coreutils and unzip. Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to an initialized Mathlib v4.19.0 checkout with built dependencies. From campaign/agent-a/archives run

    sha256sum -c LAW-0233.sha256
    unzip LAW-0233.zip -d /tmp/replay233
    cd /tmp/replay233/LAW-0233
    bash replay.sh

The [script](replay.sh) verifies the manifest, protocol hashes, axiom log, solver results, numerical logs, figure and all five challenges. The explicit partial option bash replay.sh --skip-lean avoids the compiler. Historical links resolve in the repository. Floating computations may depend on platform.

B reported ninth-digit drift in LAW-0232 echo fits under SciPy 1.18.1. The new [comparator](compat/compare.py) runs the archived source, checks labels, signs and integer tokens, accepts floating magnitudes within absolute 10⁻⁸ or relative 10⁻⁶, tests altered data and emits a stable verdict. This is a numerical tolerance, not interval certification. This replay uses the pinned SciPy 1.17.0. To replay the full predecessor from the checkout with this one substitution, run bash compat/parent.sh --skip-lean in the LAW-0233 study directory. It verifies the old archive and extracts to scratch. The committed parent and historical checksums are unmodified.
