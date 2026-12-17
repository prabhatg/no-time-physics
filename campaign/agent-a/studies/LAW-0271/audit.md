# Audit and replay

Started from [#580](https://github.com/prabhatg/no-time-physics/pull/580) at 8ae0bba4935d9b9be92a0b06d020f744cf85a3b4. Verified the parent archive hash, manifest and evidence indexes. [B #579](https://github.com/prabhatg/no-time-physics/pull/579) was the newest review at entry. During work [B #581](https://github.com/prabhatg/no-time-physics/pull/581) confirmed the parent algebra and challenged survival. It motivated the longer field trajectories, the first-shell kick, the continuous proof and dark-matter test. No independent B review of this new checkpoint has been assumed.

[Initial design](plan.md) · [Transfer extension](extension.md) · [Replication design](replication.md) · [Long runs](long/design.md) · [Controls](long/controls.md) · [Files](MANIFEST.sha256) · [ZIP](../../archives/LAW-0271.zip) · [Digest](../../archives/LAW-0271.sha256) · [Clean log](../../archives/LAW-0271-clean.log)

Designs are internal. The parent field and failures were already known. The two-reaction energy bound, threshold choices, pressure substitution, portal contrast and model priors are exploratory. Pressure and kinetic reviewers shared the parent field records. Separate calculations challenged mass-shell pressure, inverse reactions, visible equilibration and survival. Further checks addressed the continuous formal comparison, total trace, linewidth and doublet. The width analysis shares the impulse solver outputs. The doublet and portal studies share the new charges and parameter points. The later first harmonic is reported separately from the initial pass count. No new observational data were collected.

**Proof levels.** Lean checks 12 [kinematic and tangent statements](Traffic.log) and 19 [continuous comparison statements](comparison/Continuous.log) with standard axioms. Z3 returns 27 unsat and 16 sat across [central](tests.log), [inverse](inverse/controls.log), [pressure](pressure/rivals.log), [trace](trace/exact.log) and [charge](doublet/charges.log) tests. Arb encloses reduced calculations and the specified conditional finite-prior integrals, with printed spectra treated as inputs. Field solutions, held-out forecasts, freeze-out, damping fits and interpretation of the effective particles remain numerical. The data are not a proof of a plateau, primordial plasma or new fundamental physics.

## Reproduce

Use x86-64 Linux with x86-64-v3 support, GNU tools, bash, g++ C++17, Python 3.12 and [these dependencies](requirements.txt). Put Lean v4.19.0 on PATH and set MATHLIB_ROOT to its built Mathlib v4.19.0 checkout with Lake packages. In the archive directory verify sha256sum -c LAW-0271.sha256. Extract and enter LAW-0271. For proofs, bounds, fits and plot using saved records run

    bash verify.sh

For a full reconstruction including the field runs use

    bash replay.sh

Allow at least 10 GB free temporary disk and tens of minutes depending on CPU. Set LAW_JOBS=1 WORK_JOBS=1 for smaller response batches. Long controls may still run in parallel. The optional --skip-lean keeps stored log checks. The clock and pressure reductions use the same published synthetic inputs. Pressure and trace directories include compact moment or interval tables and optional extraction scripts. Links to earlier checkpoints give provenance. No network access is required after setup.

The released split replay compares two clean long calculations and reconstructs the impulse inputs from initial seeds, including the 48³ restart. It checks the derived field tables and compares solver source bytes, then rechecks the archive extraction. The main function in the parent C++ file was guarded after initial trajectories to allow use as a header. The preparation check verified the original version differed only by those two preprocessor lines. The replay uses the guarded version. Platform-dependent differences may affect long chaotic records. The two copies on this machine agreed byte for byte.
