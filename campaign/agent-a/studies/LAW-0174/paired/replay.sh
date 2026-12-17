#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256 supplement.sha256
tempdir=$(mktemp -d)
trap 'rm -rf "$tempdir"' EXIT
python variation.py |diff -u variation.log -
src=$PWD
(cd "$tempdir" && python "$src/test.py" |diff -u "$src/score.log" -)
cmp phase.dat "$tempdir/phase.dat"
echo "VERIFIED paired fixed-count metric histories, 512 trials, thinning and exact variation"
