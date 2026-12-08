# Replay T12

[Protocol](T12_protocol.md) · [Result](T12_result.md) · [Reference environment](environment.txt)

From the repository or extracted archive root, run `bash experiments/T12/replay.sh` for a checked replay in a temporary directory. It verifies the artifact manifest, repeats selection and scoring, checks all seven primary data tables, regenerates the figure, reproduces the rational certificate exactly, and repeats the independent analyzer calculation. Numerical table comparisons allow absolute and relative error of 10⁻⁹.

Selection and scoring are separate commands. Use a new directory for each replay. The selector refuses to overwrite an existing lock.

```sh
sha256sum -c protocol.sha256
sha256sum -c lock.sha256
tmpdir=$(mktemp -d)
python run.py select --out "$tmpdir"
python run.py score --lock "$tmpdir/locked.csv" --out "$tmpdir"
```

Alternatively, score the published lock without rerunning selection.

```sh
python run.py score --lock locked.csv --out "$(mktemp -d)"
```

[calibration.csv](calibration.csv) contains the two separate rest-pulse data sets. [selection_A_only.csv](selection_A_only.csv) holds every grid point and bisection with A and mass only. [locked.csv](locked.csv) fixes the chosen routes, brackets and common B forecast. The scorer verifies [the lock checksum](lock.sha256). Its outputs are [the signed quadratures and populations](readings.csv), [unnormalized complex density matrices](density.csv), [primary scores](primary.csv), [numerical and apparatus controls](checks.csv), and [the figure](T12.svg). Differences beyond the printed precision can occur with other versions of the eigensolver. The matched target, route identities, acceptance and B residuals are the quantities to reproduce.
