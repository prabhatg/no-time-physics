#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extra.sha256
root=$PWD
lean Cell.lean | diff -u Cell.log -
python guard.py | diff -u guard.log -
(cd "$w";python "$root/step.py" > walk.log;python "$root/moment.py" > moment.log;python "$root/sample.py")
python compare.py "$w"
