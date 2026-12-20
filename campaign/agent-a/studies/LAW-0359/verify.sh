#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Returns.lean "$d"
(cd "$d"
for i in source predict score independent rival records soft precision bubble match sharp certify gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Returns.lean > Returns.log || { cat Returns.log; exit 1; })
 diff -u Returns.log "$d/Returns.log"
 test "$(wc -l < Returns.log)" = 28
 if grep -Eq 'sorryAx|warning:|error:' Returns.log; then exit 1; fi
 echo 'Lean 28 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
