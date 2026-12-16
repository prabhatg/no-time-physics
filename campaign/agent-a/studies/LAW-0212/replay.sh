#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 refine.sha256 uv.sha256 review.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( for f in Matching High Angles;do lean "$f.lean"|diff -u "$f.log" -; done
  for f in verify response direct poles;do python "$f.py"|diff -u "$f.log" -; done
  python figure.py|diff -u figure.svg -
  echo 'Verified elastic shell identity, UV transfer, angular integrals, poles, rate maps and numerical controls'
) >"$tmp/head" & master=$!
( python forward.py|diff -u forward.log -
  echo 'Verified all three forward meshes and disjoint intervals'
) >"$tmp/fwd" & fwd=$!
( for m in ward loop lhc color; do bash "$m/replay.sh";done ) >"$tmp/fields" & fields=$!
( for m in dual gravity records; do bash "$m/replay.sh";done ) >"$tmp/joint" & joint=$!
status=0
for id in "$master" "$fwd" "$fields" "$joint"; do wait "$id" || status=1;done
cat "$tmp/head" "$tmp/fwd" "$tmp/fields" "$tmp/joint"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0212 replay passed"
