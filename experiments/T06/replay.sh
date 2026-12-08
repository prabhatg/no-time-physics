#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
sha256sum --check --quiet frozen.sha256
sha256sum --check --quiet manifest.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp run.py figure.py "$work/"
python "$work/run.py"
python "$work/figure.py"
python - "$work" <<'PY'
import csv
from math import isclose
from pathlib import Path
import sys
for name in ("checks.csv", "readings.csv", "density.csv", "windows.csv"):
    expected = list(csv.reader(Path(name).open()))
    actual = list(csv.reader((Path(sys.argv[1]) / name).open()))
    for i, (left, right) in enumerate(zip(expected, actual, strict=True)):
        for j, (a, b) in enumerate(zip(left, right, strict=True)):
            if a == b:
                continue
            if not isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9):
                raise SystemExit(f"{name} row {i+1} column {j+1}: {a} != {b}")
print("Four tables reproduced, including all held-out outcomes.")
PY
