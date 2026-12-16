#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 mass.sha256 spectrum.sha256 intensity.sha256 scale.sha256 review.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Edge Rare Massive; do lean "$f.lean" |diff -u "$f.log" -;done
  for f in constants intensity review;do python "$f.py"|diff -u "$f.log" -;done
  python figure.py|diff -u figure.svg -
  echo 'Verified cone, rare turns, stress moments, chart constants, shear counts, scales and diamond controls'
) >"$tmp/core" & master=$!
( for f in Spectrum Envelope Partners;do lean "$f.lean" |diff -u "$f.log" -;done
  echo 'Verified spectral limit, envelope, partner dichotomy, Haar uniqueness and countable obstruction'
) >"$tmp/proof" & proof=$!
( bash cusp/replay.sh; bash covariance/replay.sh ) >"$tmp/count" & count=$!
( bash reader/replay.sh; bash records/replay.sh; bash turn/replay.sh ) >"$tmp/paths" & paths=$!
status=0
for id in "$master" "$proof" "$count" "$paths";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/proof" "$tmp/count" "$tmp/paths"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0217 replay passed'
