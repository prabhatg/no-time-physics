#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256 rival.sha256
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
root=$PWD
lean Layers.lean|diff -u Layers.log -
python checks.py|diff -u checks.log -
(cd "$w";python "$root/field.py" >field.log;python "$root/motif.py" >motif.log;python "$root/rival.py" >rival.log)
python compare.py "$w"
diff -u field.log "$w/field.log"
python scores.py |diff -u scores.log -
echo 'Verified common layer challenge'
