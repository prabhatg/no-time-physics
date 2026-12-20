#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py normal.json Selection.lean "$d"
(cd "$d"
for i in rail optical coupled pairs check stress mass port rival railcheck gravity sky robust gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Selection.lean > Selection.log || { cat Selection.log; exit 1; })
 diff -u Selection.log "$d/Selection.log"
 test "$(wc -l < Selection.log)" = 56
 if grep -Eq 'sorryAx|warning:|error:' Selection.log; then exit 1; fi
 echo 'Lean 56 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
