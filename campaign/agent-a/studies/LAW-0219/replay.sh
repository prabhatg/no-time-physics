#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 response.sha256 short.sha256 review.sha256 cut.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Budget Chart; do lean "$f.lean" |diff -u "$f.log" -;done
  python verify.py|diff -u verify.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified height budgets, joint weighting, finite costs, timelike cut and figure'
) >"$tmp/core" & master=$!
( for f in Layers Signal;do lean "$f.lean" |diff -u "$f.log" -;done
  echo 'Verified layer bound, scalar field test, frequency tails and short windows'
) >"$tmp/proof" & proof=$!
( bash probe/replay.sh; bash ratio/replay.sh ) >"$tmp/fields" & fields=$!
( bash records/replay.sh; bash scale/replay.sh ) >"$tmp/paths" & paths=$!
status=0
for id in "$master" "$proof" "$fields" "$paths";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/proof" "$tmp/fields" "$tmp/paths"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0219 replay passed'
