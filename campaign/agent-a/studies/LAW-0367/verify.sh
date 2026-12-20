#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Work.lean "$d"
(cd "$d"
for i in order scalar gravcheck budget device material scaling spectral cost cross bulk matched gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Work.lean > Work.log || { cat Work.log; exit 1; })
 diff -u Work.log "$d/Work.log"
 test "$(wc -l < Work.log)" = 78
 if grep -Eq 'sorryAx|warning:|error:' Work.log; then exit 1; fi
 echo 'Lean 78 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
