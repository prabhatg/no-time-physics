# Reproduction and scope of verification

[Primary design commit](https://github.com/prabhatg/no-time-physics/commit/96b3c1927459f173fe15d44375aeb1387d9b3d83) · [Additional collision design](https://github.com/prabhatg/no-time-physics/commit/c330336b3ed8d8db183aaeafb50f2ef1a196dd72) · [Input hashes](freeze.sha256) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

Extract the replay ZIP, enter LAW-0130 and run the following with the pinned Python, Lean and Z3 executables on PATH.

~~~bash
bash verify.sh
~~~

The wrapper checks every archived payload hash, copies inputs to a new directory, validates the frozen files, runs the exact and numerical checks and compares regenerated outputs byte for byte. The archive digest and clean replay log are outside the ZIP. The parent LAW-0129 replay was separately verified. Different font renderers or library builds can change bytes. The numerical criterion in the specified environment is absolute error below 1e−9 on the converged integrals. All case enumerations are deterministic.

| Evidence | What is actually checked |
|---|---|
| [centroid.py](centroid.py) · [log](centroid.log) | Exact polynomial Gram integrals and matrix identities, independent curl quadrature on seven grids, normalized defects, polarization response and loop checks. The 4,096-mode matrix is evaluated analytically and by its rank-one action, without integrating 4,096 interacting field equations. |
| [collision.py](collision.py) · [log](collision.log) | Symbolic Legendre derivatives on the active branch, inverse coordinates, smooth equation, current pullbacks and exact interaction geometry for 32 configurations. |
| [observer.py](observer.py) · [audit.py](audit.py) · [log](audit.log) | Isolated rule, segment times versus closed-form margins, latch versus direct ordering, all pair marginals, loss ledger and exact probabilities. 120 base configurations with 32 status assignments each. The same program performs both margin checks. |
| [meter.py](meter.py) · [log](meter.log) | 1,728 finite threshold configurations and an additional 36 intervention rows. |
| [Inertia.lean](Inertia.lean) · [axioms](Inertia.log) | 13 Lean statements on pair exchange, reversal, bounded errors, arbitrary graph paths and sums, polarization, mixing, scalar products and loop shift. |
| [Order.lean](Order.lean) · [axioms](Order.log) | 16 Lean statements on cleared rational guards, margins, indistinguishable records, latch induction, parity, arbitrary common delay, collision threshold and conditional ledger arithmetic. |
| [solver.py](solver.py) · [witnesses](solver.log) · [SMT-LIB](queries.smt2) · [standalone](standalone.log) | 63 queries over exact reals with discrete alternatives. 50 negated consequences excluded and 13 satisfiable constructions. Standalone statuses match the Python solver. Witness parameters are checked against the corresponding algebra or computed tables. |
| [chart.py](chart.py) | Uses the retained acceleration and trigger tables. Connecting strokes guide the eye. The two endpoints in the right panel correspond to the two detour choices. |

The Lean developments use Std and log all dependencies. Integer identities apply to cleared rational instances. The solver checks pointwise real algebra. In particular, the ledger lemma takes the missing total and 3-to-1 ratio as hypotheses. The evaluator derives them separately. Continuous PDE existence, conserved current derivations, the all-dimensions spectral argument, causal readout assumptions and physical realizability are not kernel-verified. No Z3 unknown or timeout, Lean proof admission or final warning remained.

**Checks that failed or needed correction.** Low quadrature orders 6, 8 and 10 missed the tolerance. They are retained. A development formula initially interchanged electric and magnetic bias in the second speed. The independent constitutive derivative ratio rejected it at unequal fields. The corrected expression is derived in [background.md](background.md). During model replay a parity switch bit was initially counted as one unit instead of its specified two. The margin check failed and the conversion was fixed. A symbolic truth-value conversion and Lean syntax and linter issues were corrected. Neither design file changed. The full-pulse reversal, imperfect detector scores and surviving rivals are physical-model limitations.
