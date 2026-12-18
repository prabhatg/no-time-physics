# Evidence, independent review and replay

Started from [#613](https://github.com/prabhatg/no-time-physics/pull/613) at fecea426b0bcf193b5b44df412af29a17ea89374. Checked both cumulative indexes, archive checksum and full parent Lean/Z3 replay. Initially main was 7141ceba4d925679a3eddbdc9b7a85636a2dd8d8 and [B #612](https://github.com/prabhatg/no-time-physics/pull/612) was newest. [B #614](https://github.com/prabhatg/no-time-physics/pull/614) and its comment arrived after the first noncompact tests. B independently replayed #613 without recompiling Lean. Its recommendations about the trace and the compact model were tested separately. No external review of the present results is claimed.

[First forecast](forecast.md) · [Matter extension](matter-plan.md) · [Energy and motion](motion-plan.md) · [Late B protocol](B-plan.md)

## Challenge ledger

Independent reviewers were separate agents sharing project context. They received the equations and proposed claims. Their analytical suggestions contributed to the design. None of this constitutes a blinded laboratory trial.

| Challenge | Result |
|---|---|
| Mathematical reviewer sought a local balanced interface and tested the multiband obstruction | Real staggered D4 encoding works. No equivalence to compact integer dynamics. Reviewer strengthened the energy insertion proof to include degeneracies and independently exhausted the specified cutoff component. |
| Physical reviewer challenged source universality, polarity and stability | Supplied the trace control, independent helicity check, scalar improvement counterexample and alternating Green function interpretation. The trace check invalidates exact vacuum identification. |
| Independent charge review | Confirmed the induced interaction, found the exact parity-dressed pair generator and checked the bond identity. The included evaluator reconstructs the matrices directly. No unprojected 3D extrapolation. |
| B predicted a trace instability for a two-derivative term and three soft compact modes | Negative direction confirmed. First-class propagation is weaker than strong commutation. Direction-independent harmonic prediction fails. |
| Corrections during implementation | The first trace test used the wrong sign relative to the chosen Fourier curl. Direct expansion gave tr S=G₀₀. A mixed-normal Fourier index that passed both symmetry rays failed the oblique Laurent test. The corrected expression passes all three. Early Lean drafts failed to close a line polynomial and denominator simplifications. Final logs contain no proof holes. |
| Remaining failures | No ground-state solution of the compact bulk, no derived crossover, no joint nonlinear gravity and charge dynamics, no full Spin(4), no combined fit, no full eight-site partition sum. The [parent graph family](../LAW-0287/vacuum/README.md) remains a counterexample to termwise cancellation only. |

## Evidence levels

* **Lean** [Bridge.lean](Bridge.lean) and [recorded axioms](Bridge.log) contain 30 proved declarations, including arbitrary finite orthogonal spectral moments, static coupling implications, stability and counterexample algebra, the energy midpoint, exchange and harmonic identities. The field-theory and thermodynamic interpretations are external to the proof.
* **Certified finite computations** include [SymPy polynomials](algebra.py), [harmonic Gram blocks](compact.py), [exact cutoff matrices](cutoff/block.py), [Z3](gates.py) with [queries](smt/) and [results](gates.log) (12 UNSAT and 5 SAT), and [Arb](boxes.py) enclosures. The root and spectral arguments use explicit assumptions above. No unknown solver outcomes.
* **Numerical** [mode inversion](spectra.py) and [rail diagonalization](rail.py) use floating-point eigensolvers with the checks reported in the text. Exact local integer tests inside the latter precede the numerical part. Analytical derivations include the power-sum argument, asymptotic Green expansion, pole interpretation and mapping to the effective spin chain. The thermodynamic stiffness uses the cited external result.

## Reproduction

Use Python 3.12 with [requirements.txt](requirements.txt), Z3 on PATH, Lean 4.19.0 and matching built Mathlib. Point MATHLIB_ROOT to its checkout. Run **bash verify.sh** here. The optional **--skip-lean** omits recompilation. The standalone archive includes the frozen stencils, independent block evaluator, [manifest](MANIFEST.sha256), all protocols, proofs and transcripts. Parent document links resolve in the repository. A verified extracted run and the outer checksum accompany the ZIP in Agent A archives.
