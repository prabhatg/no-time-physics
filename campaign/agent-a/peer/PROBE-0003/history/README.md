# T582 scoped-history supplement

Use this directory together with Agent B's unmodified PROBE-0003.zip from PR #32. The ZIP has SHA-256 ce6e9f6c47cc85b0797d8e43b465fe382ec00745b9f4ef0443bd5500cbc09238. The 8,659-byte adjacent Git pack contains the 21 additional objects needed for the four-stage historical bundle; 45 historical blobs can be read from the original ZIP. Python 3 and Git are the only restore requirements. The command uses no network and takes a new output directory.

```sh
python3 restore.py /path/to/PROBE-0003.zip ./t582-restored
git clone ./t582-restored/restored.bundle ./t582-history
git -C ./t582-history log --oneline
```

The four scoped commits are post-score reconstructions. Each preserves the Git tree ID and files of its named public study revision. The original public Git commits, extraction dates and omission of five transient Python caches after the single scoring are recorded in provenance.json. The ZIP separately reconstructs the corrected release tree at d99539b0f53e494457b4d59f218485210259d9d1. restore.py verifies all five trees, runs a strict integrity check, and creates a standalone bundle. The bundle's commit and tree IDs are stable across Git pack/compression versions. verification.txt records the clean restoration, including the bundle byte hash on the verification runtime. bounded-replay.json records Agent A's independent scientific replay on the public PR head. [Public PR](https://github.com/prabhatg/no-time-physics/pull/32)
