# Replay T14

[Protocol](T14_protocol.md) · [Report](T14_result.md) · [Numerical environment](environment.txt)

From this experiment directory, use the frozen inputs and reference dependencies:

```sh
python replay.py
```

The replay verifies hashes, regenerates the A-only selection in a temporary directory, checks the selected route and local-state locks, and scores the published inputs in a second directory. It compares per-route tables and pass/fail flags, including the recorded 0.020 threshold miss. The figure is regenerated. All 15 outputs (including hashes and the optimization trace) can be compared byte for byte in the reference environment. The numerical verifier compares the principal tables at 1e−9 absolute and 1e−8 relative tolerance. The optimization runs on a non-unique family of solutions; other linear algebra implementations may choose a different point.

To run the two stages separately:

```sh
tmpdir=$(mktemp -d)
python run.py select --out "$tmpdir/selection"
python run.py score --lock "$tmpdir/selection/locked.csv" --out "$tmpdir/score"
```

To compare only the fixed apparatus settings across numerical environments, run the scoring command with the distributed [locked.csv](locked.csv) as the argument to `--lock`. Its companion [marginal_lock.csv](marginal_lock.csv) gives the complete conditional local density matrix in basis (vac,S,A); the scorer checks both digests. [calibration.csv](calibration.csv), [the A-only trace](selection_A_only.csv), [optimizer attempts](attempts.csv), [final Jacobian](jacobian.csv) and [frozen hashes](frozen_files.sha256) record the input preparation.

The [readings](readings.csv), [raw and conditional matrices](density.csv), [pair summary](pair.csv) and [analyzer outcomes](analyzers.csv) contain the scientific results. [primary.csv](primary.csv) gives prespecified scores, [checks.csv](checks.csv) gives numerical checks and [T14.svg](T14.svg) compares the two routes. The continuous-parameter verifier has [separate reproduction instructions](certificate/README.md).

From the extracted archive root, run `bash experiments/T14/replay.sh` to repeat the route search, rescore the sealed pair and compare all six exact-certificate tables. The numerical optimizer can reach another valid matched point with different library versions. The published lock specifies the routes used for the reported comparison.
