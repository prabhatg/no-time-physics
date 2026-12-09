# Unrun continuation designs for B124–B137

This is a **source handoff for 70 prospective numerical studies**. It captures candidate apparatuses, competing laws, forecast and evaluator code, and the data-dependent decisions for selecting a held-out intervention. No B124–B137 study was frozen or scored when this handoff was assembled. The release of record was B122 at `766416e` on public main. Five B123 studies had been scored and cleanly replayed. Use the live public evidence index to check whether B123 or any later batch has since been fully published and verified. Keep the manuscript on hold.

B118–B122 supplied the calibration retained here. The short historical inputs copied into the work directories are T320’s environment, T328’s electrical calibration and the B120 summary used by the statistical lane. The formal supplement under releasekit/formal checks implications of B118/B119 after scoring. It was run independently with Lean and Z3. It is planned for inclusion with the final synthesis and contributes zero numbered future experiments.

| Prospective batches | Working directory for the five studies | Proposed discriminating comparison |
|---|---|---|
| B124, B129, B134 | quantumwork | Unobserved material modes and recoherence, finite-duration force, and transfer under quadrature-dependent amplification. |
| B125, B130, B135 | statwork/B followed immediately by the number | Feedback, protocol reversal and spectator-dependent mobility. B125 includes the four-hop bond-index regression for the B120/T326 phase-evaluator error. |
| B126, B131, B136 | gaugework | Matter and winding on a small gauge ring, packet/energy-label weak-flavor comparisons, and finite scattering sites. G403 retests the B121 higher-representation cutoff on three fresh pulse trains. |
| B127, B132, B137 | gravitywork | Compact sources with a complete shell ledger, pressure doing work during expansion, and published clock and distance comparisons with calibration and uncertainty. |
| B128, B133 | lane118 | Finite-recoil clocks with delayed compensation, followed by orthogonal drives and a separately measured deformable material. |

## Restore and verify

Use a fresh writable workspace. Copy this directory’s contents into it and place the public project checkout at `repo/`. From that workspace fetch `origin/main` and check out its current head. Read the project and research instructions, the live evidence index, the newest released batch, and its theory checkpoint before selecting work. Compare the proposed IDs against public main and partial handoffs. Inspect any partial scoped study before attempting a new freeze.

Required tools include Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Git, Bash, GNU gzip and a Z3 4.13.3 shared library for the formal checks. Use one BLAS thread. A second machine can check the formal supplement using its pinned WebAssembly Lean replay. Some tables cite previously published experimental measurements. Preserve the source, uncertainty, calibration and distinction from simulated forecasts when carrying them forward.

After B123 has been fully published on public main, run the following from the restored workspace. Substitute the actual next uncompleted batch on future resumes.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 verify_predecessor.py 123
python3 run_one.py 124
python3 releasekit/release.py 124 quantumwork repo overlays/B124
```

The verification command reads the five ZIPs from the fetched commit, checks their SHA-256, verifies the scoped histories, and regenerates the declared targets before creating the local predecessor receipt. If the released checkpoint has already advanced beyond the requested predecessor, stop and identify the actual next unused IDs. Never generate a receipt from the preflight branch.

The local one-batch driver retains each lane’s original adaptive rules and starts only its selected batch. Each lane freezes the protocol, executable forecasts and applicable calibration in each scoped experiment before running its evaluator. The output overlay contains the five standalone studies, original archives, verified replays, current and versioned evidence, and theory checkpoint. Review the scores and archive logs, including failed controls and cross-instrument transfer claims. Then use the project’s authorized public release process to publish that overlay on the current main. Fetch the published commit and run `python3 releasekit/verify_published.py 124 overlays/B124 repo FETCH_HEAD --remote` before selecting the next batch.

The later statistical batches use the local or reconstructed statistical summaries. The gate files for the five lanes accept one batch number in this handoff. Some lane-specific notes describe the original multi-batch watcher. Use `run_one.py` to select a single batch. The release tool expects earlier verified metadata under `docs/research/` at the predecessor commit. Before the final release provide the cumulative synthesis as `gravitywork/B137.synthesis.md`. Its opening paragraph supplies the summary for the live index.

The final package can include a full 100-study download and a cumulative archive manifest. A reader can also collect and verify all 100 original ZIP blobs directly from a release checkout using `releasekit/collect_archives.py`. B137’s final cumulative report should identify the strongest shared parameter, its strongest counterexample, the independent spatial test, supplied scales and the next falsifiable comparison. B138 would start at T370 and G433 if the proposed twenty batches all run.
