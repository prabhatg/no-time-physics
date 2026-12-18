# Review, evidence levels and reproduction

The first GitHub check found Agent B #607 on main and no comments on #608 or #609. The parent at 5b6f126420f631fb021991e92e230eb25f0c3af0 passed both indexes, archive integrity and full Lean/Z3 replay. B [review #610](https://github.com/prabhatg/no-time-physics/pull/610) arrived during this study. B independently replayed #608 and #609 without rerunning Lean. B had no access to the new calculations at that point. The original pair test had already run. The additional chiral and cut calculations are a later response, not a retroactive forecast.

[First protocol](plan.md) · [Tensor extension](tensor-plan.md) · [Controls](controls.md) · [Review response](late-plan.md) · [Positive rival](hopping-plan.md)

## Challenge record

| Challenge | Check and disposition |
|---|---|
| Could projecting to even products remove the negative states? | Internal mathematical reviewer independently obtained the complementary block and identified the scalar escape. [Contact certificate](contact/README.md) closes it only with repeated powers. Distinct scalar events alone remain open. |
| Could a different reflection restore positivity? | [Two independent invertible linear maps](reflection.md) fail. Primitive pair states pass the calibration. Recoupling remains a new assumption. |
| Could the common chord factors be treated independently? | Internal physical reviewer obtained the same-lift [angular rule](cross/README.md) and independent fixed-geometry sums before seeing the main numerical output. A missing 1/75 in the reviewer's conversion was corrected. Direct, mixed and total answers now agree. |
| Could B's antisymmetric wedge explain every failure? | [Actual cut](planes/README.md) has fixed fermions. No independent strict 2 against 2 at the axial site mirror. Full diagonal boundary transfer remains open. |
| Can a stress-carrying geometry or chirality alone supply gravity? | [Stress review](stress/README.md) gives explicit balances and a single-bond counterexample. The [chiral test](chiral.md) retains negative states. No derived gauge symmetry. |

Both internal reviewers shared the problem, graph conventions and parent results. They are separate from Agent B. A draft height checker used the previous one-negative-hole vertical orientation and failed a degree assertion. The final two-negative-hole version starts downward on the second column and flips its origin upward, verified on all ten height pairs. The site-cut report records its corrected quarter-plane count. These implementation corrections did not change the original forecasts.

## Evidence levels

* Lean 4.19.0 checks 49 declarations with Mathlib v4.19.0. [Pair](Pair.lean) covers the square decomposition, transverse determinant, sign on the real simplex, permutation obstruction, class counts and final rational arithmetic. [Wedge](Wedge.lean) covers skewness, paired signs, mass determinant and chiral factors. [Star](stress/Star.lean) gives coordinate inverses, counts and shear constructions. No native reductions or proof placeholders. These are algebraic implications, not a formalization of the full path integral.
* Z3 4.15.4 reports 29 UNSAT and 18 SAT in the named reduced domains. Satisfiable models include controls. Integer masks, Gaussian integers within exact representable bounds, rational matrices and exact class enumeration check finite cases. [Arb](radius.log) bounds the tails and [length ratios](late.log). The exact Fock computation concerns one cell only.
* Physical interpretation of the Clifford, Haar and Grassmann reductions, topology, insertion support and conversion from coefficients to conditional transfer statements is analytical. No numerical Monte Carlo, observational discovery, nonlinear gravity, continuum exclusion or cosmological fit is claimed.

Extract [LAW-0286.zip](../../archives/LAW-0286.zip) and run **bash verify.sh** inside LAW-0286. Use Python 3.12.16 with [pinned packages](requirements.txt), Lean on PATH and MATHLIB_ROOT pointing to built mathlib4 v4.19.0. The option **--skip-lean** skips only compilation. [Clean replay](../../archives/LAW-0286-clean.log) · [Checksum](../../archives/LAW-0286.sha256) · [Manifest](MANIFEST.sha256). Historical links resolve in the repository.
