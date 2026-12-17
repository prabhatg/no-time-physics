# Evidence boundaries and reproduction

Read the [deep review](https://github.com/prabhatg/no-time-physics/blob/0259736983f3026114cf89a8d6d5e150fc4afce4/campaign/agent-b/handoff/deep-review-law-0192-0211-2026-12-16.md) and the [LAW-0211 review](https://github.com/prabhatg/no-time-physics/blob/0259736983f3026114cf89a8d6d5e150fc4afce4/campaign/agent-b/handoff/review-pr458-2026-12-16.md) before this study. The earlier work was already underway, so [LAW-0212](https://github.com/prabhatg/no-time-physics/pull/461) is preserved on its own branch. Local parent 5f6ea05 and published b221b5632e6b125f3df096ee6f9e02b8c80fc68b have identical trees. The [initial plan](plan.md) and generator files have a separate forecast commit (local 73423d6, GitHub 364cbf81a8820c4cf3a3f9f48d922998ef2f72ba). GitHub metadata differs from the working checkout. Rechecked main and PR comments while working. External review of the new work is pending.

## Challenges and corrections

Six internal reviewers shared the user question, prior work and inputs. The mathematical reviewers took the continuum filter and finite-moment problems separately. The physics reviewers took matter spectra, covariant amplitudes, causal orders and mirror corners. They were independent of the external Agent B review. They could see the shared working tree. Reusing a generator or a table is a correlated check.

| Objection | Disposition and evidence class |
|---|---|
| Can optimizing a dual certify a primal? | [18 Lean declarations](duality/Strong.lean) include calibration, attainment and uniqueness. [Arb](duality/interior.log) and Z3 check the concrete strict selector. The LP alone does not minimize a ratio. |
| Could a nonbinary selector beat the root? | [5 Lean declarations](Joint.lean) plus [Arb](optimization.md) and analytical global inequalities cover the full continuum. Retained the failed wider-box and curvature approaches in the derivation. |
| Are the two diagnostics commensurate? | [13 Lean declarations](order/README.md) with Arb and a numerical Poisson control. Different order roots prompted the exploratory [second gate](gate-plan.md). |
| Could an arbitrary high-mass tail defeat the bound? | [21 Lean declarations](moments/README.md) cover indeterminacy and the integrated gate comparison. Arb checks the polynomial hypotheses. The [changed-rate test](alternative.md) was designed after exclusion. |
| Does count alone select species? | [23,760 numerical rows and Arb signs](species/README.md) include unstable and unbalanced controls. Common edges, charge restoration and alternate criterion have scoped forecasts. The [bridge](bridge.md) extends earlier measurement controls. |
| Does the amplitude select an interaction? | [4 Lean declarations](amplitude/Strip.lean) check positivity, regularity and kinematics. Exact algebra, Arb on fixed formulas and numerical quadrature cover distinct claims. The forward-only restriction prevents general partial-wave matching. |
| Can the seven unwanted sectors really disappear? | [5 Lean declarations](mirror/Patch.lean) plus integer certificates and explicit failure of locality. The full-zone extension followed the corner check. |

The nine Lean sources have 66 theorem or lemma declarations with no admissions. Proof logs include selected axiom reports. Neither Arb nor the handwritten integral reductions are automatically imported into Lean. In all modules read ordinary algebra and model interpretation as analytical unless explicitly formalized. A sign bracket plus continuity certifies existence under the stated reductions. Numerical quadrature, observed search contours, estimated exponents and one Poisson realization have no claim to a continuum proof. No experimental data were generated. Historical external inputs are identified in the modules. The copied heavy-loop calculation supplies a control, not a second independent derivation.

## Clean run

Linux x86-64 with Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 on PATH and [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with dependencies and compiled imports. Set MATHLIB_ROOT to its absolute directory. See [prior cache notes](../LAW-0210/audit.md). From the [archives](../../archives) directory in a clean environment run

    sha256sum -c LAW-0213.sha256
    d=$(mktemp -d)
    unzip -q LAW-0213.zip -d "$d"
    python -m pip install -r "$d/LAW-0213/requirements.txt"
    bash "$d/LAW-0213/replay.sh"

[Driver](replay.sh) verifies hashes, scoped forecasts and source manifests before and after execution. It compares regenerated logs, CSV and figure byte for byte. Parallel groups are collected in fixed order. Differences in floating-point libraries or solver pretty-printing can affect exact replay. The [clean log](../../archives/LAW-0213-clean.log) and [digest](../../archives/LAW-0213.sha256) are external to the ZIP. Historical links resolve in the repository. The replay does not download measurements or toolchains.

## Post-archive addendum

[Review #462](late.md) arrived during publication after the initial verification above. The updated ZIP carries the original nine Lean files unchanged plus [Packet.lean](Packet.lean) with six further theorems, for 72 in ten files. [Late forecast](late-plan.md) precedes this calculation only. The new replay adds its logs and retains all earlier scores. No independent Agent B verdict on LAW-0213 is claimed.
