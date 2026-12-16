#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 relay.sha256 boost.sha256 swap.sha256 octave.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Layer Shell Swap; do lean "$f.lean" |diff -u "$f.log" -;done
  python verify.py|diff -u verify.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified moment bounds, shell aperture, source swap, curvature and finite-resource controls'
) >"$tmp/main" & main=$!
( for f in Boost Octave;do lean "$f.lean"|diff -u "$f.log" -;done
  bash tile/replay.sh
  echo 'Verified shear arithmetic, octave density, summability and geometric comparisons'
) >"$tmp/tiles" & tiles=$!
( bash current/replay.sh;bash electric/replay.sh;bash color/replay.sh ) >"$tmp/loops" & loops=$!
( bash target/replay.sh;bash attack/replay.sh;bash records/replay.sh ) >"$tmp/gates" & gates=$!
status=0
for id in "$main" "$tiles" "$loops" "$gates";do wait "$id" || status=1;done
cat "$tmp/main" "$tmp/tiles" "$tmp/loops" "$tmp/gates"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0221 replay passed'
