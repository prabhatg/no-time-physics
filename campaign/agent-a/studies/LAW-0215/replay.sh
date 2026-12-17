#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 sharp.sha256 shell.sha256 review.sha256 loop.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for t in Budget Shell Tail;do lean "$t.lean"|diff -u "$t.log" -;done
  for f in paths moment shells budget sharp;do python "$f.py"|diff -u "$f.log" -;done
  python figure.py|diff -u figure.svg -
  echo 'Verified tail, transfer, shell, cost, veto, exposure and reduced stability checks'
) >"$tmp/core" & master=$!
( bash variance/replay.sh; bash gauge/replay.sh ) >"$tmp/variance" & var=$!
( bash records/replay.sh; bash color/replay.sh ) >"$tmp/records" & rec=$!
( bash cut/replay.sh ) >"$tmp/cut" & cut=$!
( python loop.py|diff -u loop.log -; echo 'Reproduced subthreshold scalar loop on two contours' ) >"$tmp/loop" & loop=$!
status=0
for id in "$master" "$var" "$rec" "$cut" "$loop";do wait "$id" || status=1;done
cat "$tmp/core" "$tmp/variance" "$tmp/records" "$tmp/cut" "$tmp/loop"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0215 replay passed'
