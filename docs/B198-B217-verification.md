# Reproducing B198–B217

All 100 original ZIPs were extracted in clean directories. For each, the verifier checked the archive SHA-256, every member against the internal manifest, the loose research files against the originals, and the scoped commit ancestry. It then deleted the declared outputs and reran the experiment from the remaining files. All 596 declared output files regenerated to the archived hashes. There were 1685 internally checksummed entries and 218 scoped commits. The record includes 94 simulations and 6 retrospective comparisons, plus three proposed future acquisitions and unnumbered audits.

The initial commit of each scoped history contains its protocol and numeric forecasts and precedes its scores. The release verifier checks that the protocol and forecast file contents remained unchanged along the recorded ancestry. This establishes ordering in the stored histories. It cannot attest independently to the date on which a publicly available measurement was first seen. No prospective physical acquisitions are counted.

## Changes after the frozen protocols

- T520 changed replay.sh after the initial commit. The bundle preserves both versions.
- T569 changed replay.sh after the initial commit. The bundle preserves both versions.
- G630 changed replay.sh after the initial commit. The bundle preserves both versions.

Three duplicate historical comparisons were removed from the count. Their complete provisional ZIPs and histories are [preserved and replayable](../supplements/B217-historical-rechecks/README.md). T569 and G630 each froze an additional numerical forecast before their new acquisitions. The initial known-law drift and opacity checks are benchmarks inside those studies. T569 corrected an integer serialization issue in the extension. The source series added replay inventories and a retrospective T520 calculation of the uncertainty of the recoil/port ratio. G609 added a source correction and G610 added a systematic-correlation sensitivity calculation. The recorded primary forecasts and scores can be inspected at their original commits. The per-study archive-history.json lists post-freeze files and modifications; replay-targets.txt lists the files regenerated. In B217 the simulation setting called “coasting-control epoch” supplies Ωm=0.30 and zero baseline/opacity for the corresponding controls. Physical coasting is a separate rival in T569 and G632.

## Run from a checkout

Use Python 3.12, Bash and Git with the NumPy/SciPy versions recorded per experiment. G595 uses the Z3 shared library. The extra formal supplement uses Lean 4.14.0 and libz3. Paths in the receipts refer to the original ZIPs. The receipt field status summarizes reproduction, including results where neither model passed.

```sh
python3 tools/verify_b198_b217.py . --out /tmp/B198-B217-verified --jobs 4
```

Each group index links its five clean replay receipts. These receipts were produced before the single public update; the same command can independently verify a freshly fetched revision. [Evidence and replay links](evidence_B217.md) · [Verify an individual original](../tools/replay_original_archive.py) · [Collection guide](../README.md) · [Member checksums](../SHA256SUMS)
