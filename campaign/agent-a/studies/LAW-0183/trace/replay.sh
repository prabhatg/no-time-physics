#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum --quiet -c freeze.sha256
lean Fold.lean |diff -u Fold.log -
python3 -B renew.py
bash streams.sh "$tmp" |diff -u streams.sha256 -
bash fields.sh "$tmp"
python3 -B joint.py "$tmp" emit >"$tmp/joint"
(cd "$tmp" && sha256sum -c -) <joint.sha256
python3 -B joint.py "$tmp" | diff -u joint.log -
(cd "$tmp" && sha256sum -c -) <rows.sha256
python3 -B score.py "$tmp" |diff -u score.log -
python3 -B null.py "$tmp" |sed -n '/^star /,$p' |diff -u null.log -
python3 -B boxes.py |diff -u boxes.log -
echo 'Verified LAW-0183 trace'
