#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py Balance.lean "$d"
(cd "$d"
for i in moment spin adv count data reader gates recover thin light; do
 python "$i.py" > "$i.log"
done
python figure.py
)
python compare.py "$d"
if [[ ${1:-} != --skip-lean ]]; then
 (cd "$d"; lean Balance.lean > Balance.log || { cat Balance.log; exit 1; })
 diff -u Balance.log "$d/Balance.log"
 test "$(wc -l < Balance.log)" = 50
 if grep -Eq 'sorryAx|warning:|error:' Balance.log; then exit 1; fi
 echo 'Lean 50 checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
