#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Exchange.lean "$d"
(cd "$d"
for i in pump ticks confirm attack block load stress aperture diffusion nonlocal cross contest leakage reverse gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Exchange.lean > Exchange.log || { cat Exchange.log; exit 1; })
 diff -u Exchange.log "$d/Exchange.log"
 test "$(wc -l < Exchange.log)" = 31
 if grep -Eq 'sorryAx|warning:|error:' Exchange.log; then exit 1; fi
 echo 'Lean 31 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
