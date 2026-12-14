# Reproduction and scope

[Study archive](../../archives/LAW-0120-replay.zip) · [Digest](../../archives/LAW-0120-replay.sha256) · [Clean run](../../archives/LAW-0120-clean.log) · [Manifest](MANIFEST.sha256) · [Versions](environment.txt)

Check the ZIP with sha256sum -c LAW-0120-replay.sha256 in the archives directory. Unzip and enter LAW-0120. Run **bash verify.sh** with the listed executables on PATH. It checks the manifest, copies only inputs into a temporary directory, regenerates tables, solver scripts, axiom outputs and figure, then checks the manifest again. Exact file matching assumes the recorded runtime including library versions and fonts. Equations and numerical comparisons have separate tolerances. No network or random seed is used. Within the ZIP, repository-level links point to the corresponding paths in the checkout.

## Sequence

1. [Primary freeze](https://github.com/prabhatg/no-time-physics/commit/3e46dea24aa8e2a9a4d1dbeae7f62c75ef1a6a5d) precedes the station sweep. The same commit records the recovered [clean LAW-0119 log](../../archives/LAW-0119-clean.log).
2. [History, energy and gate extension](https://github.com/prabhatg/no-time-physics/commit/ee47fd0c002b30cfea1ce25347d266512aa60906) follows the initial sweep. The lifetime optimization is exploratory.
3. [Irreversible alternative](https://github.com/prabhatg/no-time-physics/commit/df70cc7d7520d9b4f9cbca867fb40d2062c79214) follows the order objection. Copying an additional classical sign into a separate reservoir after the comparison is a further review control. The asserted full reset of a closed device remains unproved.

## Computation map

| Source | Check |
|---|---|
| [stations.py](stations.py) | Sparse two-site operators, complete probability normalization, binomial survival, energy, loss ledger, four settings and static link residuals. Both tested gap scales multiply the same charge block. |
| [history.py](history.py) | Exact sign enumeration in floating point for D≤5, charge-dependent rivals, order and readiness. |
| [cascade.py](cascade.py) | Four integrated stage occupancies and direct state amplitudes for the two bath choices. The algebraic absorption problem avoids a finite time cutoff. |
| [collective.py](collective.py) | Local-number sectors, exact second moments and finite bounds, 55-digit square roots, weighted-path optimization. |
| [transfer.py](transfer.py) | Conditional legs under three boosts and three sight angles, stress improvement and detector impulse. |
| [figure.py](figure.py) | Figure directly from the unit-gap reuse rows. |

The main 120 charge and gain rows close to 4.7×10⁻¹⁵ or better. Largest stationary residual is below 4.6×10⁻¹⁶. The 10⁻¹⁰ numerical threshold is small relative to the nonzero contrasts under test. It is not an experimental uncertainty. All numerical rows are model-generated.

## Formal support

* [Storage.lean](Storage.lean) proves 17 statements including finite saturation, surviving paths, conditional cutoff, reversibility, arbitrary-list paired amplitude bounds, the cumulative implication and detuning. [Kernel reports](lean.log)
* [Collective.lean](Collective.lean) proves six statements including finite Cauchy via sums of squares and the deficit sandwich. [Kernel reports](collective-lean.log)
* [Record.lean](Record.lean) proves four statements about removing silent steps, invariance, record preservation and an opposite-release obstruction. [Kernel reports](record.log)

These are kernel-checked implications on the displayed types, using integers after clearing denominators where appropriate. The quantum channel construction, Cauchy on operators, infinite-lead scattering, path spectrum, asymptotics, open-system realization and gravitational assumptions remain analytic arguments. The verifier rejects proof gaps, warnings and errors.

[adversary.py](adversary.py) produces [32 SMT-LIB queries](queries.smt2) over quantifier-free linear integers and nonlinear reals. Each has a ten-second Python solver limit. [Z3 output](solver.log) contains 24 unsatisfiable failures and eight satisfiable consistency witnesses, several fixed deliberately for reproducibility. [Witness replay](witnesses.log) uses the actual charge paths, gates, actuator and stress examples. A first command-line export rejected an integer product under linear logic. Replacing the binary multiplication with a conditional corrected the encoding. [Standalone Z3](standalone.log) then reproduced all results with no unknowns. No solver statement certifies a physical postulate.
