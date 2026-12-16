#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 edge.sha256 contrast.sha256 resum.sha256 smooth.sha256 hybrid.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Modes Cone;do lean "$f.lean"|diff -u "$f.log" -;done
  python magnet.py|diff -u magnet.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified cone transport, wave recurrence, two contrasts, iteration and figure'
) >"$tmp/core" & master=$!
( lean Repair.lean |diff -u Repair.log -; bash hybrid/replay.sh ) >"$tmp/proof" & proof=$!
( bash marks/replay.sh; bash labels/replay.sh ) >"$tmp/fields" & fields=$!
( bash records/replay.sh; bash landau/replay.sh; bash stress/replay.sh ) >"$tmp/paths" & paths=$!
status=0
for id in "$master" "$proof" "$fields" "$paths";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/proof" "$tmp/fields" "$tmp/paths"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0220 replay passed'
