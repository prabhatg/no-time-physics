# B198–B217 · Clocks, recoil and independent spatial records

This download contains the consolidated findings, 100 original ZIPs with scoped Git histories, frozen predictions, code, inputs, readings and figures, 20 groups of replay logs, the cumulative evidence index and unnumbered explanatory and verification supplements. The original study files are stored once in their individual ZIPs. To make all study links work offline, extract the collection to a new directory and run the following there. The first command verifies the outer member manifest, verifies each original and expands the study directories without running their experiments.

```sh
python3 tools/unpack_b198_b217.py .
python3 tools/verify_b198_b217.py . --out replay-recheck --jobs 4
```

Read the [consolidated report](docs/B198-B217-synthesis.md), [theory checkpoint](docs/theory-after-B217.md), [evidence index](docs/evidence_B217.md) and [future acquisitions](docs/B218-proposed-test.md). Numerical replay needs Bash, Git, Python, NumPy, SciPy and libz3. The supplementary proof additionally uses Lean 4.14.0. Primary-source links and historical references lead outside the collection.

GitHub generates this ZIP from the distribution commit. After extraction, enter its top-level directory. The [member manifest](SHA256SUMS) verifies the released files independently of GitHub’s ZIP compression or enclosing directory name.
