# Review and reproducibility

The parent is [#617](https://github.com/prabhatg/no-time-physics/pull/617), fd5bd7e489fc127f778d8ceeeab92c42cacd66c3. Its indexes, archive and full Lean/Z3 replay passed locally. [B #616](https://github.com/prabhatg/no-time-physics/pull/616) was the latest available review at the start. The parent had no comments then. [B #618](https://github.com/prabhatg/no-time-physics/pull/618) arrived during the Lean work and was read with the comment on #617. B reported a passing parent replay with Lean skipped. The follow-up [forecast](B-plan.md) addresses its challenges. No external review of the completed LAW-0290 is claimed.

Two independent reviewers received the proposed equations, shared context and predictions. The study author implemented all checks. The mathematical reviewer supplied the stationary first-crossing argument and a continuum example. Both reviewers found the transverse decay, and the physical reviewer supplied the width bound from the bare diagonal. The bright-channel reduction came from the mathematical review. The [extension](edge-plan.md) discloses the non-blind tests. Direct numerical diagonalization uses separate matrix and vertex code and shares the same physical inputs. It is an implementation check, not an independent experiment.

| Objection | Disposition |
|---|---|
| Frequency-only positivity could exclude all common-cone models | [Narrowed](cone.md). Exact finite-pole bound. Spatial dependence changes the numerator. An isolated stationary lowest pole still obeys a stronger restriction for the stated wave pencil |
| Nonlinear recoil might require a faster or negative-energy field | Positive target and common principal symbol in the classical matter theory. No quantum gravity, global existence or radiative stability proof |
| Bare mass subtraction might destabilize the vacuum | Exact row bounds and two block determinants. Width has a strict fixed-gap lower bound. Varying the lower gap defeats its extrapolation |
| Real dispersion might imply a particle | [Failed](decay.md). Kinematically open rod emission with nonzero on-shell matrix element. The rest width is a leading perturbative coefficient. A direct frequency check supports the bright interval |
| Exact lattice spectral edge might imply lattice microphysics | [Failed](edge.md). Infinite-label rival. A finite tower changes the late-time answer |
| Harmonic fields or radiation automatically repair a defective source | Divergence mismatch survives. No consistent emission rate for this prescription |
| GRB timing fixes a universal lattice cutoff | [Conditional](observations.md). Emission lags and species matching matter. The boost redshift test requires extra stationary data |
| Compact confinement and gravitational waves are opposite phases | [Open](string.md). Full second-order coefficient in fixed parity and finite open strips. No bulk phase inference or justification for adding a fitted nonabelian force |
| Can a background be ruled out by relational readings? | No. Two rescalings and correlated detector control survive |

## Evidence classes

* **Proved in Lean** [32 declarations](Cone.lean) with [axiom report](Cone.log). Exact pole secant and strict reciprocal bound including the coincident argument, scalar frame and momentum identities, slope and saturation implications, Schur numerator, coefficient inequalities, shell, width and expansion arithmetic, envelope given tangent inequality, crossing, harmonic principal factor, redshift and calibration identities. The operator and continuum arguments are analytical. Lean does not derive Einstein dynamics, matrix perturbation theory, analytic differentiation, trigonometric concavity or the decay vertex from an action.
* **Certified by Z3** [17 UNSAT and 9 SAT](gates.log) for [explicit real algebraic models](smt/). All SAT witnesses are rechecked. **Exact arithmetic** uses SymPy and rational counting. **Arb** encloses the finite roots, angular width bounds and observation conversions given the derived formulas. Input and modeling uncertainty is separate. Two draft Lean tactic failures were repaired with a multiplied equality and a final ring normalization. No solver unknown counted as evidence.
* **Numerical** results comprise the separate 505-direction diagonalization, quadrature of a spectral heat kernel and finite strip eigensolutions. They are synthetic checks. No new experimental data, fits or posterior probabilities. Full precision input assumptions are recorded in the scripts. Measured comparisons have primary links in [observations](observations.md).

## Replay

Python 3.12 with [requirements](requirements.txt), Z3 on PATH and Lean 4.19.0 with matching built Mathlib. Export MATHLIB_ROOT pointing to that checkout and run **bash verify.sh** here. **bash verify.sh --skip-lean** skips recompilation. The verifier checks the [manifest](MANIFEST.sha256), the three forecast hashes, all regenerated logs, each standalone SMT-LIB query and the Lean axioms. The clean extracted log and archive SHA accompany the ZIP. Links to earlier studies resolve in the repository. No earlier code is needed for replay.
