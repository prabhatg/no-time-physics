#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Inverse.lean "$d"
(cd "$d"
for i in bulk solve null phys rival sample phase gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Inverse.lean > Inverse.log || { cat Inverse.log; exit 1; })
 diff -u Inverse.log "$d/Inverse.log"
 test "$(wc -l < Inverse.log)" = 42
 if grep -Eq 'sorryAx|warning:|error:' Inverse.log; then exit 1; fi
 echo 'Lean 42 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
