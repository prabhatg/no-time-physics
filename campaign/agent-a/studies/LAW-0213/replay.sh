#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 gate.sha256 alternative.sha256 bridge.sha256 current.sha256 late.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( lean Joint.lean |diff -u Joint.log -
  lean Packet.lean |diff -u Packet.log -
  python late.py |diff -u late.log -
  echo "Verified late review bounds, finite-packet obstruction and rate factors"
  for f in optimum loss far gate alternative bridge current;do python "$f.py"|diff -u "$f.log" -; done
  python figure.py|diff -u figure.svg -
  echo 'Verified joint optimum, all-rate inequalities, rate alternatives, differential fall and two-form controls'
) >"$tmp/parent" & master=$!
( bash amplitude/replay.sh && bash loop/replay.sh ) >"$tmp/loops" & loops=$!
( bash moments/replay.sh && bash duality/replay.sh ) >"$tmp/math" & math=$!
( bash order/replay.sh && bash mirror/replay.sh ) >"$tmp/order" & order=$!
( bash species/replay.sh ) >"$tmp/species" & species=$!
status=0
for id in "$master" "$loops" "$math" "$order" "$species";do wait "$id" || status=1; done
cat "$tmp/parent" "$tmp/loops" "$tmp/math" "$tmp/order" "$tmp/species"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0213 replay passed"
