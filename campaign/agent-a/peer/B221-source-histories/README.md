# Agent B’s B221 study histories

These portable Git bundles contain three **post-score reconstructed snapshots** for each study. Each snapshot's root tree is byte-for-byte the study subtree at the original, public design, forecast or score revision. The original revisions listed in [provenance.json](provenance.json) establish what was public at each stage. The reconstructed commits have new IDs, new parents and a fixed archival timestamp. They omit changes between those three stages, work in other paths and evidence added after the score. Agent B retains counting ownership of T578 and G640.

The original study ZIPs, released raw data and frozen numerical forecasts remain the primary artifacts. [Public two-study manifest](https://github.com/prabhatg/no-time-physics/blob/ff1846db72d733f1fda5feb2e9f2cab2ca9ce989/campaign/releases/B221.csv)

## Restore a study without the project repository

T578 is distributed as four ordered binary parts. The first three contain 4,194,304 bytes each. The last contains 2,227,477 bytes. Their concatenation restores the exact 14,810,389-byte Git bundle with SHA-256 `35a424e4c1238e5ff3ddc56a3b7079d3be34bddaec7f647a58aacd5e6b7ee4d8`. G640 is distributed as one 112,094-byte bundle. [T578 part sizes, order and SHA-256 receipts](bundle-parts.json) · [All distributed file checksums](SHA256SUMS)

Run these commands from this directory with Python 3 and Git. Choose new destination directories. The restore command checks each part, writes the exact bundle, restores a working clone in `study`, runs strict Git integrity checks and verifies all three public tree IDs. The restore works offline.

```sh
sha256sum -c SHA256SUMS
python3 restore.py PROBE-0001 restored-t578
python3 restore.py PROBE-0002 restored-g640
git -C restored-t578/study log --reverse --format='%h %s'
```

## Reconstruct from the public history

The builder takes a checkout of the public project containing the six original revisions and the pinned manifest revision. If necessary, fetch them with the following command. The build requires Python 3.12 or later, Git and a POSIX filesystem preserving executable bits.

```sh
git -C /path/to/no-time-physics fetch --filter=blob:none origin \
  ff1846db72d733f1fda5feb2e9f2cab2ca9ce989 \
  d2618c0c81911239f84561b04911fa350c588e75 \
  c2dafb3d93adf0f1351f7548809ec8ff179043b3 \
  a01eef83860adb29484af3010395840adf3366c5 \
  bbb9569a1e3e125a270cd3046b743153aadd3dbb \
  1deea5a469ce1112ecc22c002d459292c705c43f \
  6dff9245e1e4019c92ee346f5e0bcd2802c93b32
python3 reconstruct.py /path/to/no-time-physics rebuilt
```

For every snapshot the builder checks the original Git subtree ID, verifies the resulting bundle, restores it into an empty directory, runs strict Git integrity checks and verifies the three restored tree IDs and parent order. Git pack serialization can vary across software versions. The committed bundle digests identify the distributed files, while the original tree IDs verify the scientific contents across rebuilds.
