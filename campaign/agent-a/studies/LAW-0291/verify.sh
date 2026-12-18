#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 repair.sha256
for f in poles threshold angular waves readout magnetic boxes gates grid ratios review_tests; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 16
test "$(grep -c ' sat$' gates.log)" = 10
test "$(grep -c '^theorem ' Stable.lean)" = 36
test "$(grep -c 'axioms' Stable.log)" = 36
if grep -E 'sorryAx|ofReduceBool|warning|error:' Stable.log; then exit 1; fi
echo '16 UNSAT and 10 SAT, 36 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Stable.log -
  echo 'Full Lean replay passed'
fi
python - <<'PY'
from pathlib import Path
import re
files=sorted(Path('.').glob('review-*.md'))
rows=[int(i) for f in files for i in re.findall(r'^\| \[(\d{4})\]',f.read_text(),re.M)]
assert rows==list(range(192,292))
print('Review coverage: 100 distinct studies in order')
PY
