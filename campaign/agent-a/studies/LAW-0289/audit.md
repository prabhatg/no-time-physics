# Review, scope and replay

Started from [#615](https://github.com/prabhatg/no-time-physics/pull/615) at 688574ad6ab28d953b9df0c981fd023dd21e89ca. Both evidence indexes, archive integrity and the full parent Lean/Z3 replay passed. Initially main was 58085b57b2dbd1ace81f3a31e9a094cbd0bd92bf, [B #614](https://github.com/prabhatg/no-time-physics/pull/614) was the latest review and #615 had no comments. The fifty-study [deep review #616](https://github.com/prabhatg/no-time-physics/pull/616) arrived during the scattering work. B replayed #615 without Lean, confirmed the variance relation and proposed the boost clock. The extra boost, lattice, nonlinear and electric tests are identified by separate protocols. No B review of this study is claimed.

## Challenge ledger

The independent mathematical and physical reviewers were separate agents given the candidate equations and shared project context. The study author wrote the replay code. Suggestions that shaped later forecasts are disclosed below.

| Objection | Check and disposition |
|---|---|
| Swaps alone need not have nonzero amplitude | Mathematical reviewer supplied the open-patch rank argument and cubic trace argument. Analytical with finite rank lemmas. Does not extend to anisotropic or nonanalytic bands, singular amplitudes or a bath exchanging momentum |
| The current might be a discretization error | Mathematical reviewer derived the free local stresses. [Exact local test](ward.log) passes free conservation. Physical reviewer strengthened the degenerate-block result to continuous deformations. A dressed free theory can have zero resonant amplitude |
| Could the frame explain the discrepancy? | Physical reviewer proposed a translating frame and two-state control. Both reviewers checked the current and the ADM matter contraction independently. Mechanical recoil survives only under the state and boundary assumptions in [rods](rods.md) |
| Could the expansion relation fix the medium? | Both reviewers recovered the isolated-solid extension. Physical reviewer gave the entrainment counterexample. A kinetic lower bound cannot be used as a full line prediction |
| Does positive local mixing solve the common-speed problem? | The mathematical reviewer found the fast branch and the large-field failure. The later gradient-pencil bound rules out a simple repair, under its stated assumptions |
| Does the boost clock give an autonomous time standard? | A shared coordinate interval is recoverable for nonzero P in an inertial patch. Common cuts, winding and calibration remain independent resources |
| Are immobility and confinement the same? | Projection gives an exact four-charge law with no pair state. Screening gives a finite upper bound. No SU(3) matching |

## Evidence limits

* **Lean** [Recoil.lean](Recoil.lean) and [Boost.lean](Boost.lean) prove 37 declarations with [axioms](Recoil.log) and [boost axioms](Boost.log). They include finite commutator implications, cyclic additivity, rank algebra, gradient contraction, characteristic bounds, recoil and binding arithmetic, the uniform-remainder square theorem and clock. No field continuum limit, functional derivative calculus or quantum gravity is formalized.
* **Certified** [Z3](smt/) gives 23 UNSAT and 6 SAT across [algebraic tests](gates.log) and [projected graph tests](charge.log). SAT witnesses are checked. The first uncollapsed 3D parity search was interrupted after completing the first two exclusions and stalling at the 2-by-2 square. The revised projected parity relaxation proves the lower bounds more directly. No unknown is counted as evidence. The separate constructive configurations certify attainability.
* **Exact symbolic and interval** calculations cover local polynomial identities, finite commutators, the Clifford representation, kinetic blocks, the radial integral and Arb enclosures. The cubic code checks the density recursion assuming the scalar and tensor transformation laws. The continuum proofs and physical interpretations are analytical. The original estimate Ψ<1.01 for the coarse uniform upper bound was too tight. The actual bound 1.012567 passes the kinetic requirement. A missing trigonometry import was removed by keeping π symbolic in the finite product lemma. Draft Lean failures were repaired without weakening a physical test.
* The eight-site net curvature sum and the full low-tension compact spectrum are unchanged open tasks. No new cosmological abundance, numerical fit, observational detection or proof of a background-free theory is claimed.

## Reproduction

Use Python 3.12 with [requirements.txt](requirements.txt), Z3 on PATH and Lean 4.19.0 with matching built Mathlib. Set MATHLIB_ROOT to the checkout. Run **bash verify.sh** here or **bash verify.sh --skip-lean** to omit recompilation. The [manifest](MANIFEST.sha256) covers all study files except itself. The separate archive SHA and clean extracted output accompany the ZIP. Links to earlier reports resolve in the repository. Reproduction needs no previous study files.
