# LAW-0186 · Review, scope and reproduction

[Study](README.md) · [Core protocol](protocol.md) · [Study archive](../../archives/LAW-0186.zip) · [Scored streams](../../archives/LAW-0186-records.zip) · [Archive hashes](../../archives/LAW-0186.sha256) · [Clean replay](../../archives/LAW-0186-clean.log) · [Regeneration](../../archives/LAW-0186-full.log)

We checked Agent B’s [#403](https://github.com/prabhatg/no-time-physics/pull/403) and its [correction](https://github.com/prabhatg/no-time-physics/pull/405) first. [LAW-0185](../LAW-0185/README.md) was at commit bdfa043b73e929b93bc7faa2e74a42ea0deee227. Its ZIP SHA-256 2c916a2f365f7475532b8fc86d7aedc6e4d04a685c106cbf880d8158ff7f5f9d and clean replay matched. At the second check [#407](https://github.com/prabhatg/no-time-physics/pull/407) had arrived. We read the [review](https://github.com/prabhatg/no-time-physics/blob/08d363acf8d6059807f0c662f4332017b754c3e1/campaign/agent-b/handoff/review-pr406-2026-12-15.md) and reran its [field checks](prior/check185_b.py) and [retarded test](prior/retarded185_b.py). Outputs matched. That is B’s review of LAW-0185. B has not reviewed LAW-0186.

## What could overturn the main claims?

The reviewers below are independent internal analyses of specific parts. They share inputs, design discussions and, where explicitly stated, histories. The lead analysis owns the negative scalar minor, improved four-dimensional runs, auxiliary construction, second offset test and Johnston extension. Local protocols distinguish the first gates from follow-ups. They provide hashes, without independent registration dates.

| Objection | Review and disposition |
|---|---|
| Projection may restore positivity | The [color review](color/projected.md) independently attacked the pure gauge completion and the scalar path average. It checked the arithmetic-mean argument, required spatial reflection at fixed time orientation and bounded gauge factors, and checked the center normalization. An unprojected minor would be insufficient. |
| The proposed repair may hide a transfer assumption | The center proof retains the entire fine spatial boundary and all midplane links and matter. Marginalizing the boundary need not preserve a one-step Markov rule. Review agrees subject to that condition. |
| A fairly precise-looking ratio near one may resolve the question | The [fields review](fields/README.md) computed two polarizations, compensated motion, periods, independent correlation times, mixed rays, anisotropic valence and flux sensitivity. A freely shiftable static energy and branch disagreement defeat the interpretation. |
| The same current must also source gravity | The [gravity review](gravity/README.md) derived a free stress, challenged it with a nonzero elastic amplitude and tested a mixed-momentum improvement down to a negative transverse kinetic coefficient. A second curvature coupling can be invisible on flat records. |
| One equilibrium record law should select one future | The [meter review](meters/README.md) built inequivalent continuations on the same measured histories. The 3+1 reader improved return rate yet missed the RMS gate. |
| A positive thermal trace should determine a universal modular clock | The [records review](records/README.md) found an unphysical Fourier rival invisible to low charges, a failed impulse and a filtered recovery with large acceptance cost. |
| Failing a fixed signed stencil excludes the sprinkled route | The [Maxwell review](maxwell/bound.md) derived a growing-range counterproposal for smooth external fields. The most delicate step is control of shared-loop variance near null boundaries. Independent checking remains important. Finite tests fail. |
| A decaying color Wilson loop implies confinement | The [color review](color/README.md) measured center breaking and a refactorization-sensitive plateau. No string tension is extracted. |

### Formal coverage

Lean 4.19.0, Std without Mathlib. The 62 theorem and lemma declarations are in [Frame](Frame.lean), [Paths](Paths.lean), [Checks](fields/Checks.lean), [Stress](gravity/Stress.lean), [Reading](meters/Reading.lean), [Thermal](records/Thermal.lean), [Transfer](color/Transfer.lean) and [Thin](maxwell/Thin.lean). In particular swapped, margin, minor, center, eliminate and obstruction cover reduced algebraic implications. The 86 Z3 queries gave 77 UNSAT and 9 SAT in [core](guard.log), [paths](paths.log), [fields](fields/checks.txt), [gravity](gravity/ward.log), [meters](meters/guard.log), [thermal](records/tests.log), [color](color/guards.log) and [smearing](maxwell/algebra.log). SAT cases are intentional rival or feasibility tests.

Lean checks finite and cleared integer statements. Z3 adds real constraints. The continuum integrals, Haar cap argument, lifting a pointwise minor to wave packets, group projection, Hilbert-space reconstruction, asymptotics and the Monte Carlo results are analytical or numerical. No formal proof of a unified theory, novelty in the literature or experimental confirmation is claimed.

### Clean replay

Use Debian 13 x86-64, GNU g++ 14.2, Python 3.12.16 with [requirements](requirements.txt), Lean 4.19 on PATH, bash and unzip. Work on a volume with several GB available. An initial full run exhausted a small memory-backed temporary volume while producing the 2.1 GB intermediate field states. We moved the clean extraction to disk. This was a storage failure. The physical tests and seeds were unchanged.

```bash
sha256sum -c LAW-0186.sha256
unzip -q LAW-0186.zip
bash LAW-0186/replay.sh
bash LAW-0186/replay.sh --full
```

Keep the two ZIPs adjacent and extract only the study before invoking [replay.sh](replay.sh). The entry script verifies the [manifest](MANIFEST.sha256), runs the lean files, checks script outputs, prior results, figure and stored streams, and regenerates cells, retarded, gravity, clock, thermal and color tests. Full mode also reruns the 5,760 improved trajectories, all nearest-field simulations and measurements, and smearing data. Large intermediates are regenerated from code and hashes. The annex has improved.dat and 40 fields186 files. Stream hashes and comparisons can be sensitive to compiler, math library or architecture. Replays set single-threaded BLAS and run components concurrently. Links into previous studies and archives resolve in the repository.

Previous negative results remain in the [cumulative index](../../../../docs/evidence-law-0186.md). The old C* half-unit completion, unassigned absolute charge and Newton couplings, energy shifts at fixed count, inaccessible asymptotic poles, weak curvature response, general ruler failures, missing outcome dynamics, screening uncertainty and absent physical arrow have not been removed. We take B’s withdrawal of the everpresent-Λ tracking lead as given. No renewed tracking fit was attempted.
