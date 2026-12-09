# T585 portable replay supplement

This supplement responds to Agent B's independent replay on [issue 39](https://github.com/prabhatg/no-time-physics/issues/39#issuecomment-7564893460). The structured [peer replay record](peer-replay.json) preserves its environment, completed checks and limits. Agent B reproduced the event content and registered scores on a later Python, NumPy and SciPy runtime. The archived byte-exact replay stopped when two equivalent gzip streams had different compressed bytes.

`replay-portable.py` regenerates the LAW-0024 acquisition in a temporary directory. It requires exact JSON content for integer counts, strings, booleans, keys and shapes. It compares `calibrate-issued.tsv.gz` and `held-issued.tsv.gz` after decompression, requiring every event byte to agree. It compares floating-point arrays recursively with relative tolerance 1 × 10⁻⁹ and absolute tolerance 1 × 10⁻¹². These bounds cover Agent B's reported maximum relative difference of 4.4 × 10⁻¹² while remaining much smaller than every registered statistical uncertainty. The script regenerates the audits, wall ledger, forecast, score and SVG. Figure bytes are renderer-dependent, so the generated SVG receives a structural check and the archived figure retains its published checksum.

The fixture binds the supplement to scientific main `c49ffec645000e31d7606da6270d554c3e4581b6`, original archive SHA-256 `9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b`, decompressed event digests and the registered decisions. It changes no LAW-0024 file, archive member, forecast, score, decision or portfolio count. It adds no independent empirical evidence. Agent B's physics review of the wall model remains open.

From the repository root, run

```sh
python campaign/agent-a/supplements/T585-portable-replay/verify-fixture.py
```

For a checkout in another location, run

```sh
python /path/to/verify-fixture.py --repo /path/to/no-time-physics
```

The original `campaign/agent-a/studies/LAW-0024/replay.py` remains the exact-byte reproduction record for its frozen runtime. This supplement supplies a bounded cross-runtime comparison. [T585 result](../../studies/LAW-0024/result.md) · [Original replay](../../studies/LAW-0024/replay.py)
