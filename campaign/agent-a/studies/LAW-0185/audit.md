# Challenge ledger and replay

[Protocol](protocol.md) · [Free extension](better.md) · [Manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0185.zip) · [Hashes](../../archives/LAW-0185.sha256) · [Clean log](../../archives/LAW-0185-clean.log)

Parent [#404](https://github.com/prabhatg/no-time-physics/pull/404), commit 17e2778cf073872b616b50215a6fbea0f65e689e. LAW-0184 archive SHA-256 50a52ac048f29e124ff04c7cb2213cbd3069092ab9cce7e7ead8336347bc212c. The prior standard replay matched, using its separate record archives. The new study needs no parent archives at runtime.

[Agent B #403](https://github.com/prabhatg/no-time-physics/pull/403) motivated the causal alternative. The [#405 handoff](https://github.com/prabhatg/no-time-physics/blob/14d062ba6ff2f4a01871606d5d52ddc8dd44d92a/campaign/agent-b/handoff/review-pr404-2026-12-15.md) arrived during this work. It accepted LAW-0184 and corrected the applicability of #403. We replayed [B's scripts](prior/README.md), including the tensor count and P counterexample. B has not reviewed this new result. The six component reviewers below shared the generator or design, with separate analyses. These are internal adversarial checks. The charged feedback, frontiers, free repair and running interpretation are the lead analysis. Local freezes record design sequence, without external timestamps. The signed variance argument, modular comparison, Euclidean polarization obstruction, charged boost test and OPAL budgets include exploratory follow-ups.

| Challenge | Result and limitation |
|---|---|
| Mathematical field review. Can signed weights restore the expected tensor? | [Maxwell](maxwell/README.md) constructs the mean cancellation, then identifies a divergent variance contribution for a fixed finite stencil. Its continuum and Poisson arguments are analytical. It leaves increasing support open. |
| Physical geometry review. Is the flat action a G measurement? | [Gravity](gravity/README.md) separates joint and bulk responses. A fitted normalization can mimic agreement. The Euclidean comparison supplies a spin-two action and a Ward-breaking rival, without nonlinear backreaction. |
| Independent timing review. Does the instrument assume simultaneity? | [Meters](meters/README.md) uses a count lens, shifted grids and independently generated lab clouds. Reversal preserves the readings. General pair failure retained. |
| Receiver and entropy review. Does an erased tag imply restored interference? | [Records](records/README.md) adds a finite battery, explicit launch losses and a frequency rival. Pure link statistics do not determine a universal clock or Born outcomes. |
| Expansion review. Can a single count fix the history? | [Cosmos](cosmos/README.md) tests DESI DR2 contrasts with covariance, verifies a global power-law floor and keeps crashes in the stochastic denominator. It tests an external closure, without fitting a clock from the finite graphs. |
| Color review. Is a zero loop evidence for a string? | [Color](color/README.md) derives a center selection rule and a competing center-only model. Include the adjoint and late-start disagreement. Large physical separation and nuclear binding remain untested. |
| Self-check. Can matter repair the missing sign? | Every non-gradient curvature is lifted at zero background by the scalar. The sign obstruction survives. A signed real action or a reconstructed quantum theory would change the hypotheses. |
| Self-check. Does matching the free axis fix all rays? | Mixed momentum splits two polarizations. The matching coefficient fails a corner kinetic test even though it passes the low-momentum calibration. No general impossibility beyond this family. |

## Formal scope

Lean 4.19.0 with Std, no Mathlib. **63 new theorem or lemma declarations** across [Frame](Frame.lean), [Maxwell](maxwell/Maxwell.lean), [Intervals](gravity/Intervals.lean), [Lens](meters/Lens.lean), [Tape](records/Tape.lean), [Count](cosmos/Count.lean) and [Center](color/Center.lean). B's prior chain file adds six. **89 Z3 queries, 75 UNSAT and 14 SAT**, across [core](guard.log), [Maxwell](maxwell/algebra.log), [gravity](gravity/checks.log), [lattice](gravity/lattice.log), [meters](meters/guards.log), [records](records/guards.log), [expansion](cosmos/guards.log) and [color](color/guards.log). SAT includes intended rivals. UNSAT applies to the encoded constraints.

Core names include boost, nulls, noSymmetricResponse, twoLengths, variance, transverseBound, lower, splitIdentity and corner. Lean uses cleared integer identities and inequalities. The real domain checks include the full margin box and arbitrary nonzero matching ray. The symmetric-response theorem uses integer kernel values and only equality with zero. None of these tools certifies the generating physics, Monte Carlo convergence, raw measurements, determinant series, spectral reconstruction, continuum variance argument, interacting reflection positivity or cosmological model. The finite statistical and analytical claims stand separately.

## Reproduce

Use Debian 13 x86-64 with POPCNT, GNU g++ 14.2, Python 3.12.16 and [pinned packages](requirements.txt), bash and Lean 4.19.0 on PATH. The replay sets single-threaded BLAS. It runs component jobs concurrently. Exact stream hashes may depend on compiler, math library and architecture. Use the following from the archive directory.

```bash
sha256sum -c LAW-0185.sha256
unzip -q LAW-0185.zip
bash LAW-0185/replay.sh --full
```

The default rescores saved Maxwell and color records. Full mode also regenerates them. The [entry script](replay.sh) checks design digests, Lean, solver results, prior scripts, all core CSV files, the figure and component comparisons. Sample indices and stochastic initialization are in the code. Short traces are block summaries with deterministic regeneration. Large intermediate streams are hashed or compared in temporary storage. Published logs retain the actual failures of scientific gates. The checked archive is self-contained for replay. Links to older studies resolve in the repository.

The [parent study](../LAW-0184/README.md) and [cumulative index](../../../../docs/evidence-law-0185.md) retain the original identifiers, failed predictions, half-charge completion, sector mixing, film non-identification, cosmological shift sensitivity and uncalibrated couplings. A new free scalar test cannot retire a fermion, charge-lattice or phase-structure failure. The manuscript remains on hold.
