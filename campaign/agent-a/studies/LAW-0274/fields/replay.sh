#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp full.py ward.py score.py "$tmp/"
(cd "$tmp"; python -B ward.py; python -B score.py >score.log)
diff -u score.log "$tmp/score.log"
diff -u epochs.dat "$tmp/epochs.dat"
python -B entropy.py | diff -u entropy.log -
echo 'Six-field Galerkin phase controls and energy checks passed'
