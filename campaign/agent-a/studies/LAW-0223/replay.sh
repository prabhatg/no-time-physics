#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 both.sha256 reader.sha256 layers.sha256 shell.sha256 exposure.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Transport Layers;do lean "$f.lean"|diff -u "$f.log" -;done
  for f in pair layers shell exposure;do python "$f.py"|diff -u "$f.log" -;done
  bash reader.sh|diff -u reader.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified layer projections, null inverse, occupancy and finite readers'
) >"$tmp/main" & main=$!
( bash wave/replay.sh;bash vacuum/replay.sh ) >"$tmp/prop" & prop=$!
( bash endpoint/replay.sh;bash records/replay.sh ) >"$tmp/record" & record=$!
( bash orbit/replay.sh;bash triple/replay.sh ) >"$tmp/paths" & paths=$!
( bash response/replay.sh;bash shear/replay.sh;bash matter/replay.sh ) >"$tmp/response" & response=$!
status=0
for id in "$main" "$prop" "$record" "$paths" "$response";do wait "$id" || status=1;done
cat "$tmp/main" "$tmp/prop" "$tmp/record" "$tmp/paths" "$tmp/response"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0223 replay passed'
