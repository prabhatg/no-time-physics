# LAW-0210 · Evidence boundaries and replay

**Continuity.** Verified [#453](https://github.com/prabhatg/no-time-physics/pull/453) head 8cae8fd9fb1254d0a95fd0e259b140d36645efd5, tree b356215a52ad57424eb47f09582f94cc2b6a94dd, both cumulative indexes and the original archive SHA-256 422f83c91f32ab82c97d3f8caa2440c0a65af2ae744eb0e3acd968cdc84679e4. Extracted separately and replayed, matching the saved log. The [earlier audit](../LAW-0209/audit.md), including all static, moving, spin, pole, causal, mirror, color and detector controls, still applies. No prior study is overwritten.

Read Agent B's [#454](https://github.com/prabhatg/no-time-physics/pull/454) and [#455](https://github.com/prabhatg/no-time-physics/pull/455), including supporting calculations. Main at 9289f56da88394ae40548f31a2ad29669d832bbd includes [the handoff](https://github.com/prabhatg/no-time-physics/blob/9289f56da88394ae40548f31a2ad29669d832bbd/campaign/agent-b/handoff/review-pr453-2026-12-16.md). Checked for further reviews during work. This study stacks on Agent A's reviewed head. Agent B has not yet reviewed these results.

## Forecast sequence and independent attacks

- [Initial forecast](plan.md) and [inputs](freeze.sha256) preceded new scores. The effective model reuses the inherited sharp filters, mass and charge inputs. [Relativistic follow-up](relativistic-plan.md) was prompted by an independent gravity reviewer inspecting prior moments. It is exploratory relative to the original plan. [Schur forecast](schur-plan.md) precedes the relativistic comparison. The first sufficient bound failed. A changed test weight and the independent reviewer's tighter arctangent estimate are post-score. [Enumeration](discrete-plan.md) follows the near-critical result. The numerical closeness was discovered in old inputs. It cannot be treated as a preregistered prediction.
- Six internal adversarial studies have separate protocols, checks and reports. [Gravity](gravity/README.md) tests free fall, unbounded event density and an independent Schur estimate. [Charge](charge/README.md) tests the direct cutoff against inclusive observations and alternative portals. [Decay](decay/README.md) reconstructs a singlet loop and attacks the triplet assumption. [Records](records/README.md) replaces the channel erasure comparison with a cost and delay challenge. [Bath](bath/README.md) challenges switch engineering and prices a replacement. [Color](color/README.md) probes mirror support, the running sign and transport. These are internal checks with shared project assumptions, distinct from Agent B's GitHub review. Follow-up hashes document scope and ordering, without providing independent timestamps.
- [Proof map](joint.md) lists all 53 declarations across 14 Lean files. Kernel proofs include real integrals and convergence. Integer lemmas in auxiliary studies check local implications. No earlier project proof objects are assumed. Z3, SymPy and exact fractions certify specified finite statements. Arb and Acb bounds apply to the formulas at fixed inputs, excluding experimental uncertainties unless explicitly varied. Numerical draws use inherited seeds or documented new draws. No new measurements. External inputs and references are linked in each report.
- [Continuum arguments](stability.md) including the Fourier and variational reductions, spectral theorem, field interpretation and limit exchanges beyond the stated lemmas remain analytical. The model is covariant at the quadratic action level. The binding calculation is instantaneous. No extension of the old moving-state, full decay, stress, vacuum or cosmology conclusions follows automatically. The independent causal scale is conditional. No unique new-physics signal is established.

## Replay

Linux x86_64, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 and [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with its pinned dependencies and compiled oleans. The Mathlib environment is external to the archive. With that release initialized, set MATHLIB_ROOT to its absolute directory. In the Mathlib directory a standard cache preparation is

```sh
lake exe cache get Mathlib/Analysis/SpecialFunctions/Integrals.lean Mathlib/MeasureTheory/Integral/DominatedConvergence.lean Mathlib/MeasureTheory/Integral/IntervalIntegral/IntegrationByParts.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/FieldSimp.lean Mathlib/Tactic/Positivity.lean
```

From the archives directory, with Lean 4.19.0 on PATH, a clean Python environment and MATHLIB_ROOT exported, run

```sh
sha256sum -c LAW-0210.sha256
d=$(mktemp -d)
unzip -q LAW-0210.zip -d "$d"
python -m pip install -r "$d/LAW-0210/requirements.txt"
bash "$d/LAW-0210/replay.sh"
```

[Driver](replay.sh) verifies the manifest and protocol hashes, then compares output byte for byte. It uses one BLAS thread. For a different machine or solver release, investigate any changed rounding or solver text before accepting it. Source copies in subdirectories let the archive run independently of the checkout. Historical links refer to the repository. The cumulative index, archive digest and [clean log](../../archives/LAW-0210-clean.log) live outside the ZIP.
