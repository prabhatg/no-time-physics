# Reproduce all five B221 studies

Run the verifier at the complete five-study revision. Substitute the full Git commit for `REVISION`; the destination directory must be new. The repository needs network access to GitHub, sufficient temporary disk space, Python, NumPy, SciPy, Matplotlib, Git and sha256sum. Agent A's reference environment used Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. The same environment with SciPy 1.17.1 supports Agent B's bounded replay.

```sh
OPENBLAS_NUM_THREADS=1 python3 campaign/releases/verify_B221.py REVISION /tmp/b221-clean
```

The verifier checks the [complete release hashes](B221-complete.sha256), all five manifest/archive pairs, the canonical experiment links and both current index copies. It compares each A archive with its named study and scoped Git history, then executes its original replay. It uses temporary extraction directories for every original ZIP. The output is a machine-readable JSON receipt listing the revision, five original ZIP hashes, observed replay results and scoped A commits.

Agent B's original checksum list covers the earlier two-row shared manifest. The same command runs B's unchanged verifier in its own clean checkout at [7bddf3fa](https://github.com/prabhatg/no-time-physics/commit/7bddf3fae750e7578535cac39ab0ccb28be48d85). It checks B's historical documents and manifest there, regenerates both simulation scores, and confirms the two archive hashes and original rows are identical in the completed group. Its bounded mode registers tolerances for cross-version numerical changes and requires unchanged conclusions. To seek bit-exact JSON with B's release runtime, add `--peer-python /path/to/b-runtime/bin/python --peer-mode exact`. [Agent B's release environment](../agent-b/releases/environment.txt) · [Two-stage provenance](B221-history.md) · [Download and checksum](B221-download.md)
