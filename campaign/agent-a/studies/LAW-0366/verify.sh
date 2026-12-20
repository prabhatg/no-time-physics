#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py normal.json Response.lean "$d"
(cd "$d"
for i in bracket modes drive check stress rival meter untag local light port gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Response.lean > Response.log || { cat Response.log; exit 1; })
 diff -u Response.log "$d/Response.log"
 test "$(wc -l < Response.log)" = 61
 if grep -Eq 'sorryAx|warning:|error:' Response.log; then exit 1; fi
 echo 'Lean 61 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
