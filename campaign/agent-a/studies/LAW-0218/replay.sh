#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 response.sha256 fringe.sha256 cost.sha256 detector.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Noise Cost; do lean "$f.lean" |diff -u "$f.log" -;done
  python checks.py|diff -u checks.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified noise, occupancy and count cost, calibrations, interference and figure'
) >"$tmp/core" & master=$!
( for f in Transfer Fringe;do lean "$f.lean" |diff -u "$f.log" -;done
  echo 'Verified radial integral, convolution powers and fringe separation'
  bash spectrum/replay.sh
) >"$tmp/proof" & proof=$!
( bash orbit/replay.sh; bash geometry/replay.sh ) >"$tmp/geometry" & geometry=$!
( bash records/replay.sh; bash variance/replay.sh ) >"$tmp/paths" & paths=$!
status=0
for id in "$master" "$proof" "$geometry" "$paths";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/proof" "$tmp/geometry" "$tmp/paths"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0218 replay passed'
