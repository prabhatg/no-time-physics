#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Shear.lean "$d"
(cd "$d"
for i in meter cut disp clock rapid sign pion noise zeros phase residual gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Shear.lean > Shear.log || { cat Shear.log; exit 1; })
 diff -u Shear.log "$d/Shear.log"
 test "$(wc -l < Shear.log)" = 49
 if grep -Eq 'sorryAx|warning:|error:' Shear.log; then exit 1; fi
 echo 'Lean 49 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
