#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 band.sha256 completion.sha256 review.sha256
for f in Optical Response Limit; do lean "$f.lean"|diff -u "$f.log" -;done
python exact.py|diff -u exact.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in inverse independent bands completion continuous diagnostics born; do python "$f.py"|diff -u "$f.log" -;done
  echo 'Verified inverse current, retained spectra, common-scale rivals, continuous family and threshold iterations'
) >"$tmp/main" & root=$!
( for m in matrix spin metric collider decay;do bash "$m/replay.sh";done ) >"$tmp/fields" & field=$!
( for m in gravity records bath color;do bash "$m/replay.sh";done ) >"$tmp/probes" & obs=$!
status=0
for id in "$root" "$field" "$obs"; do wait "$id" || status=1;done
cat "$tmp/main" "$tmp/fields" "$tmp/probes"
test "$status" -eq 0
python figure.py | diff -u figure.svg -
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0211 replay passed"
