# Replay and evidence map

Extract the ZIP and run **bash verify.sh** in LAW-0099 with [these builds](environment.txt). The script verifies all hashes, copies only inputs, sources, scripts and documentation into an empty temporary directory, regenerates the numerical files, figure and proof logs, and compares every byte. It does not need the previous checkout or network. Other library or floating-point builds may change output hashes. Inspect numerical tolerances before interpreting any difference. The chaotic failed fixed-point iterates in particular are build sensitive.

## Order of decisions

The local Git snapshots below preceded their respective scores. The linked public commits preserve the corresponding trees. Public upload times are separate from local design order. One author implemented both predictions and checks. There is no independent review or blind experimental dataset.

| Snapshot | Tests and artifacts |
|---|---|
| [Protocol](protocol.md) · [tree](https://github.com/prabhatg/no-time-physics/commit/bba5b41eba8ddf60862fc3bb6d7bd15ce0b38710) | [Stress](vacuum.log), [composition of symmetries](selection.log), [charge census](scan.csv) |
| [Extension](extension.md) · [tree](https://github.com/prabhatg/no-time-physics/commit/63e00b242670bab3baab897da40300d8c486c80b) | [Breaking tests](breaking.log), [flavor profiles](profiles.log), [forces](force.log), [thermal history](reheating.log) |
| [Radiative tests](radiative.md) · [tree](https://github.com/prabhatg/no-time-physics/commit/be074e20b69986f10ab4d2bf6aaf6d1f83590918) | [Mass matrix checks](radiative.log) |
| [Repair](repair.md) · [tree](https://github.com/prabhatg/no-time-physics/commit/9ba9cc554f5464bd2b0729f5b6979d931f02aa95) | [Regular and high precision runs](repair.log) |
| [Visible inventory](visible.md) · [tree](https://github.com/prabhatg/no-time-physics/commit/f359e16b34bf1231c78f4f099f6ea2d9549ffe72) | [Counting, perturbations and exploratory instability](visible.log) |

The profile minimization, quartic completion and [arbitrary precision test](quartic.log) are exploratory responses to failures. The registered calculations are retained. For each numerical log the Python program has the same stem. Plot data come from [the two histories](roll.csv), [reheating](thermal.csv), the profile log and the analytical quartic coefficients.

## Formal scope

[Lean source](Balance.lean) · [kernel dependencies](lean.log) · [SMT queries](checks.smt2) · [answers](solver.log).

Lean checks 16 implications using Std. These include determinant charge sums, the allowed order, the weak obstruction, the Higgs parity rule, the singlet lower bound under the specified cubic condition, graph propagation, the scaled mass moment and particle budgets, the quartic inequality and transfer bookkeeping. Each theorem's statement records its hypotheses. Integer results for scaled moments use the supplied sum-of-squares identity. The extension to real variables is by the written algebra. The kernel does not establish the underlying quantum gravity law, the anomaly formula or any observed spectrum.

Z3 returns ten exclusions and four witnesses. The witnesses give q=l=1 with seven singlets, coefficients 4/9 and −2/9 for the lower supersymmetric extremum, two scalar pair masses squared equal to one, and the unstabilized imaginary spectator direction with coefficient −5/3. The corresponding field calculations appear in selection, breaking, repair and quartic respectively. No solver unknowns are accepted. [Regeneration script](reproduce.sh) · [clean verifier](verify.sh) · [content hashes](MANIFEST.sha256).
