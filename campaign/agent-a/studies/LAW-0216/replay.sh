#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 stronger.sha256 extra.sha256 local.sha256 cone.sha256 interference.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Transfer Local Cone;do lean "$f.lean"|diff -u "$f.log" -;done
  for f in check controls scale;do python "$f.py"|diff -u "$f.log" -;done
  python figure.py|diff -u figure.svg -
  echo 'Verified transfer, proper signs, cone coefficient, density thresholds and interference controls'
) >"$tmp/core" & master=$!
( bash noise/replay.sh; bash logs/replay.sh ) >"$tmp/noise" & var=$!
( bash probe/replay.sh; bash records/replay.sh ) >"$tmp/records" & rec=$!
( bash loop/replay.sh ) >"$tmp/loop" & loop=$!
status=0
for id in "$master" "$var" "$rec" "$loop";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/noise" "$tmp/records" "$tmp/loop"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0216 replay passed'
