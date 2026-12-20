#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Transport.lean "$d"
(cd "$d"
for i in detector transfer geom color physical rival gravity moment links gates; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Transport.lean > Transport.log || { cat Transport.log; exit 1; })
 diff -u Transport.log "$d/Transport.log"
 test "$(wc -l < Transport.log)" = 37
 if grep -Eq 'sorryAx|warning:|error:' Transport.log; then exit 1; fi
 echo 'Lean 37 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
