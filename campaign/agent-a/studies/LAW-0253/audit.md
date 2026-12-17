# Review and reproduction

Base [#542](https://github.com/prabhatg/no-time-physics/pull/542) at 43dfd6326c9c1efbf5f3a794cb363d1097624833. Agent A checked [#541](https://github.com/prabhatg/no-time-physics/pull/541) and the follow-up on #540 before starting. Fetched [B's review](https://github.com/prabhatg/no-time-physics/blob/d0ff3427e0e7ec229814c86151a4d192d92fd008/campaign/agent-b/handoff/review-pr542-2026-12-17.md) and checked the comment on #542 during work. B independently replayed the parent. B has not reviewed these new results at writing. [Plan](plan.md) preceded scoring. [Grid](grid.md) and [response](response-plan.md) specify the primary cases. [Follow-up](stress.md) is exploratory. The target was already known. The six internal adversarial evaluations shared the parent and relevant plasma inputs. They are separate derivations, not independent empirical replications.

| Challenge and result | Lean | Z3 UNSAT / SAT |
|---|---:|---:|
| [Core](Trace.lean) local balances, drift and growth implications. Stability objection upheld for a cone | 18 | 9 / 5 |
| [Pressure](pressure/README.md) arbitrary rapid release with specified stress. Slow escape remains | 8 | 4 / 2 |
| [Fourier](fourier/README.md) B ideal window replicated, thermal and shape degeneracy upheld | 7 | 4 / 4 |
| [Low](low/README.md) lower scale loophole conditional, one decay fails | 4 | 2 / 2 |
| [Rival](rival/README.md) one fitted coupling and prompt bath evade identification | 12 | 6 / 3 |
| [Kinetic](kinetic/README.md) distributed momenta challenge cold reversal. Late reversals open | 13 | 4 / 2 |
| [Records](records/README.md) timing bypass constrained under hard budget, storage rival survives | 12 | 4 / 3 |

**74 Lean results, 54 Z3 queries** including witnesses. Lean checks named algebraic steps and prints dependencies. Differential comparisons, trace reduction, contour and information arguments are analytical. Arb encloses the selected conservative monodromy at 160 and 224 bits and verifies drift inequalities at 128 and 192. Pressure bounds concern tabulated splines conditional on their numerical input. No interval enclosure of the homogeneous cosmological trajectories, nonlinear release or sky spectra. Baseline warnings from B's script are retained. The grid uses first sampled events. The first prototype undersampled the near-separatrix period, so the final quadrature clusters at the turn and enlarges logit coverage. A preliminary multiprocess sensitivity run reused scaled EOS knots across mass changes. That run was discarded. All reported sensitivities clear the cache per job and reproduce the central scores. Early archive testing caught a shared-library relative path after changing directories. Replay now passes an absolute temporary path.

From campaign/agent-a/archives use x86-64 Linux, Python 3.12.16, [versions](requirements.txt), g++ 14.2.0 and a built Mathlib for Lean 4.19.0.

```bash
sha256sum -c LAW-0253.sha256
unzip LAW-0253.zip
cd LAW-0253
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

Both modes verify the manifest and design hashes and regenerate the core logs, plot, trajectories, synthetic trial counts and component outputs. Skip mode uses archived proof logs. Full mode recompiles Lean. Exact diffs may depend on platform, arithmetic libraries and solver versions. The archive contains the inherited [EOS](eos/flow.py) inputs from LAW-0252, but relative links to earlier studies require the repository. [ZIP](../../archives/LAW-0253.zip) · [Checksum](../../archives/LAW-0253.sha256) · [Clean runs](../../archives/LAW-0253-clean.log).
