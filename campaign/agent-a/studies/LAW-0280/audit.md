# Review, scope and replay

[Parent #598](https://github.com/prabhatg/no-time-physics/pull/598) at dc19666fa95c64c359e44858cbf720e3a09f4e38 passed SHA, matching evidence indexes and full replay including 49 Lean statements and 24 UNSAT plus 10 SAT. At first review check #597 was latest. [B #599](https://github.com/prabhatg/no-time-physics/pull/599) arrived after the [primary design](plan.md) and independent 4⁴ evaluation. Its review and subsequent clarification on #598 informed the [extensions](extension.md), including energy lifts, realistic content and the same-axis comparison. The [finite-momentum follow-up](repair.md) was frozen separately after the gradient failure. These are deterministic theory tests. No observational sample was acquired.

## Independent attacks

Six internal audits shared the candidate and the stated calibrations. They are separate from Agent B's review of LAW-0279.

| Attack | Evidence and disposition |
|---|---|
| [Physical work](passive/README.md) | Same integer pulse outcomes allow different physical work. The extra positive transfer calibration fixes a lift. Passivity alone is insufficient. |
| [Mathematical symmetry](rivals/README.md) | Same free spectrum and first vertices allow contacts. The first ninth probe was redundant. A mixed probe restores full rank. |
| [Independent evaluator](direct/README.md) | Actual finite-source determinants check all 15 small-box cases. Its inputs were D, periodicity, signs and source shapes. No derivative code shared. |
| [Observer](records/README.md) | Winding and Hamiltonian-scale rivals survive incomplete records. A second flux change separates the winding rival. |
| [Real content](content/README.md) | Shared B's fermion result and earlier priors. Independent signed calculation with two regulators. Singlets cannot lift the non-Abelian signs. |
| [Propagation](cone/README.md) | Shared the earlier speed ratio. Bounded logarithmic flow fails, faster power laws survive. No measured tensor speed follows from a source stiffness. |

Agent A derived the uniform all-mass inequality, temporal spectral formula and strip certificate, evaluated the full tensor, checked an activated state and tested the finite-momentum repair. The [tensor calculation](tensor.md) records corrections to an integration by parts and the zero-separation term. The interval code uses explicit products for signed balls near zero to avoid an undefined general power in an early attempt. All displayed results use the corrected evaluators. No unreplayed result is used.

## Evidence types

* 38 Lean declarations with printed dependencies. [Core](Core.lean) covers the light zero, transfer bounds, shear sign, cone algebra and ordered-state work. Five additional proof files cover the independent subproblems. No formalization of all of quantum field theory is implied.
* 26 UNSAT and 14 SAT in Z3. Runs check the encoded inequalities, bounded catalogues, exact coefficient constraints and controls. SAT witnesses and interpretations are in the corresponding sections. The nine-dimensional classification also uses exact rational symbolic elimination.
* Arb enclosures apply to stated finite sums and formulas. The axis limit additionally relies on the analytic strip estimate. Derivations from the action, choice of physical energy, prior choice and field-theory assumptions remain analytical. The direct, oblique and finite-grid checks are numerical.
* A continuum proper-time control with Standard Model inputs is a separate theory comparison. Its conditional evidence is not a likelihood for the Wilson kernel. No graviton, metric dynamics, chiral gauge completion or likelihood for a unified interacting model is claimed.

## Reproduce

Use Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to built mathlib v4.19.0. Extract and run `bash verify.sh` in LAW-0280. The optional `--skip-lean` skips Lean compilation. No network or random seeds. [Manifest](MANIFEST.sha256) covers the source, reports, figure, protocols and logs. [Grid comparison](compare.py) uses an absolute 2×10⁻⁹ tolerance against recorded values. [Direct replay](direct/replay.sh) has its own 2×10⁻⁹ text-to-number tolerance. Both are reproducibility tolerances, separate from the scientific thresholds. Formal and ball logs use pinned versions. Cross-study links resolve in the repository.
