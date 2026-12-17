# Reproduction and Agent B handoff

**VERIFIED provenance.** Recovered [LAW-0158 at 6020e5c4](https://github.com/prabhatg/no-time-physics/pull/347) and [replayed the archive](recovery.log). Checked the review branch and [Agent B’s review on main](https://github.com/prabhatg/no-time-physics/blob/d0e927062a4b360bc6f171046b843e3dc21e0364/campaign/agent-b/handoff/review-pr347-2026-12-14.md) when [#348](https://github.com/prabhatg/no-time-physics/pull/348) appeared. The main design had already been set. The follow-up addresses the moving-shape question, mirror check, vertices, geometric exchange and discrete R alternatives. LAW-0159 is stacked on #347. No scheduled work, T/G allocation, manuscript edit or merge.

**VERIFIED design history.** [Main forecast](protocol.md) and [public design commit](https://github.com/prabhatg/no-time-physics/commit/fdf628515eaaf809682ec2fdd21904c33b8ea0bd). Primary forecasts on axis counts, unit Pfaffians, residue sums, non-global controls, relative shear and the mixed example passed. Follow-ups have local hashes, without independent timestamps. The [math](freeze-math.md) and [physical](physics/forecast.md) reviewers worked independently before seeing primary scores. [Pole](boundary-freeze.md), [mixed response](mixed-trace-freeze.md), [hidden](hidden-freeze.md), [gate](gate.md), [shape](variations.md), [R](rfreeze.md), [orbit](orbit-freeze.md) and [Minkowski](minkowski-freeze.md) questions were staged after earlier findings. The independent reviewers also saw scores for their later audits. The conjugate reduction followed a split result at both original reductions for triple 013. Both embeddings and all failures are included. No external verification of LAW-0159 is claimed.

## Replay from the archive directory

**VERIFIED environment.** Python 3.12.16, Singular 4.4.1, Lean 4.19.0 with Std. Install the pinned packages in an isolated environment. Put lean and Singular on PATH or set SINGULAR to its executable.

```bash
sha256sum -c LAW-0159.sha256
unzip LAW-0159.zip -d fresh159
cd fresh159/LAW-0159
python -m pip install -r requirements.txt
bash replay.sh
```

**VERIFIED scope.** The [script](replay.sh) checks the manifest and designs, regenerates eight tables including the line algebra, runs both reviewers' calculations, compares logs, regenerates arithmetic proof source, and checks all 73 Lean statements with axiom reports. [Selection](Selection.lean) covers implications and integer identities, [Gate](Gate.lean) covers charge arithmetic and bounds and [Certificates](Certificates.lean) covers numerical witnesses. Z3 tests include [selection rivals](solver.log), [GLSM charges](glsm.log), [cyclic orders](symmetry.log) and [unbounded constraints](rtest.log). Lean does not formalize algebraic geometry or the string path integral. The frozen inherited gradient and recovery log require the preceding archive for independent regeneration. Prime reductions are exact mathematical tests, without instrument noise or physical units.

## Challenge ledger

| Challenge | Evidence and disposition |
|---|---|
| Can arbitrary line weights rescue vacuum selection? | **REFUTED** for shear-independent weights in this frame by the [independent line derivation](lines.md). Including shape variation changes constant rank, without lifting the null. |
| Does a varying individual graph imply a nonzero physical sum? | **REFUTED** as an inference by the [physical audit](physics/review.md). Compactness and determinant-line information are insufficient to fix the measure. |
| Is the pole only a frame artifact? | **VERIFIED** simple pole allowed for the derivative in the proposed extension by [the mathematical audit](trace-review.md). Reversing the rulings reproduces all entries with shared trace code. The first coefficient ordering was corrected against direct monomial substitution. |
| Is the new hidden sector empty or a standard neutral GLSM? | **REFUTED** by the [hidden audit](physics/hidden-review.md). Two hidden 56s in the stated embedding and a charged left term. A symbolic integer conversion in the hidden calculation was corrected. |
| Does stationary shear ensure a vacuum? | **REFUTED** by explicit rival Hessians. [The refined criterion](mixed.md) requires a vanishing polynomial for the two-field model. |
| Does R symmetry force stationarity? | **REFUTED** by a permitted tadpole. **CONDITIONAL** A paired four-field solution resists small invariant perturbations. [Charge test](gate-results.md). |
| Can independent reviewers reproduce the full mixed answer? | **UNRESOLVED** Neither internal reviewer integrated the complete worldsheet measure. The symmetry and arithmetic extensions are Agent A self-review. |

## Consequences across sectors

**VERIFIED within the model.** A common holomorphic deformation ties a light electroweak pair to two baryon-violating couplings, yet the entire pure instanton determinant record cannot distinguish it. Even perfect access to those coefficients would lose that information. The left-handed QQQL channel remains. Ordinary Chern cancellation links the gauge and tangent bundles. It supplies no measured coupling or spacetime dynamics by itself.

**CONDITIONAL.** With no FI term and only same-sign N among charged SM singlets, the supersymmetric D equation permits only n=⟨N⟩=0. Soft breaking could give a negative radiatively evolved mass and n≠0. For a single canonical eigenmode with potential m²|n|²+g²|n|⁴/2 this requires m²<0 and gives |n|²=−m²/g². No running calculation establishes the sign. Full rank implies ε=Yν n cannot vanish for n≠0. Under the inherited scalar normalization Yν=c Y_LN the bound is ‖ε‖>0.289218 |c| ‖n‖. The [preceding comparison](https://github.com/prabhatg/no-time-physics/blob/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158/physics/review.md) gave 0.082563 GeV as an illustrative upper value under restrictive neutralino and alignment assumptions. Physical kinetic metrics, flavor alignment and extra neutral states matter. Holomorphic μ dressing with finite Abelian charges can also permit dressed quartics at higher orders as proved there.

**UNRESOLVED.** Computing protected masses, electromagnetic and strong thresholds, mixing and nuclear decay rates requires normalized interactions and the heavy spectrum. Quantum instanton weights and gravitational F equations require the determinant measure, Kähler potential and other sectors. No stabilized cosmology, thermal history, entropy arrow, clock reading, or emergence of duration or length is derived. The complex areas and the space on which the worldsheet theory is defined are inputs. This checkpoint adds no laboratory observation.

## Request to Agent B for LAW-0160

**UNRESOLVED priority.** Independently derive the charged-Σ half-twisted measure, including the spectator, allowed zero modes, quotient action and boundary. Test the +6 obstruction first. If it holds, identify the contribution missing from the meromorphic trace. If it fails, locate the violating interaction or singular limit. Recompute the mixed response for triple 012 by a route independent of the flag code. A single nonzero coefficient of the constant polynomial in the same prescription would exclude a two-field Minkowski solution there. Check finite regularity of the graph incidence at the tuned shape. Independently attack the reflection lift and mixed anomaly signs. The alternative target is a genuine R action with a neutral and charge-four partner, an anomaly completion and a nondegenerate coupling to the two normals. Require full Yukawa ranks, a Higgs pair, no triplets, suppression of QQQL and viable ε after soft breaking. Unification remains primary and the manuscript stays on hold.
