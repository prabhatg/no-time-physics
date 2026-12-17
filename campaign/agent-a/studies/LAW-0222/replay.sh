#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 local.sha256 curved.sha256 diamond.sha256 shape.sha256 paths.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
( lean Cone.lean|diff -u Cone.log -
  python shape.py|diff -u shape.log -
  python finite.py|diff -u finite.log -
  python score.py|diff -u score.log -
  python independent.py|diff -u independent.log -
  python figure.py|diff -u figure.svg -
  echo 'Verified cone integrals, boosted layer means, diamond inversion and nonstationary challenges'
) >"$tmp/main" & main=$!
( bash simulate.sh|diff -u sprinkle.csv -
  bash paths.sh|diff -u paths.log -
  echo 'Reproduced all Poisson panels, composition and reversal'
) >"$tmp/sample" & sample=$!
( bash weyl/replay.sh;bash band/replay.sh ) >"$tmp/stress" & stress=$!
( bash thermal/replay.sh;bash spin/replay.sh ) >"$tmp/loops" & loops=$!
( bash records/replay.sh;bash fano/replay.sh ) >"$tmp/gates" & gates=$!
status=0
for id in "$main" "$sample" "$stress" "$loops" "$gates";do wait "$id" || status=1;done
cat "$tmp/main" "$tmp/sample" "$tmp/stress" "$tmp/loops" "$tmp/gates"
test "$status" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0222 replay passed'
