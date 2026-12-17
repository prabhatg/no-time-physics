#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 cost.sha256 ir.sha256 layer.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for t in Scale Cost;do lean "$t.lean"|diff -u "$t.log" -;done
  for f in score cost layers;do python "$f.py"|diff -u "$f.log" -;done
  python figure.py|diff -u figure.svg -
  echo 'Verified calibration, response transfer, finite density obstruction and approximation bounds'
) >"$tmp/core" & master=$!
( bash cuts/replay.sh; bash records/replay.sh ) >"$tmp/cuts" & cuts=$!
( bash shape/replay.sh; bash color/replay.sh ) >"$tmp/shape" & shape=$!
( bash packet/replay.sh ) >"$tmp/packet" & packet=$!
status=0
for id in "$master" "$cuts" "$shape" "$packet";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/cuts" "$tmp/shape" "$tmp/packet"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0214 replay passed'
