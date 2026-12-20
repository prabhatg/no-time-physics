#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cp *.py *.js "$temp/"
for script in *.py *.js; do
  log=$(basename "$script" ".${script##*.}").log
  if [[ $script == *.py ]]; then (cd "$temp"; python "$script") > "$temp/$log"
  else (cd "$temp"; node "$script") > "$temp/$log"; fi
  if cmp -s "$temp/$log" "$log"; then echo "$log exact"
  elif [[ $log == gates.log ]]; then
    diff -u <(grep -E ' (un)?sat$' gates.log) <(grep -E ' (un)?sat$' "$temp/gates.log")
    echo "Z3 verdicts exact, witnesses checked by solver"
  else
    python - "$temp/$log" "$log" <<'PY'
from math import isclose
from sys import argv
import re
def tokens(path):
    return re.findall(r'[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][-+]?\d+)?|[A-Za-z_]+|[^\s]',open(path).read())
a,b=map(tokens,argv[1:])
assert len(a)==len(b)
for x,y in zip(a,b):
    if x!=y:
        assert isclose(float(x),float(y),rel_tol=5e-9,abs_tol=1e-13),(x,y)
print(argv[2],'matches with numeric display tolerance')
PY
  fi
done
cmp finite.dat "$temp/finite.dat"
test "$(grep -c ' unsat$' gates.log)" = 15
test "$(grep -c ' sat$' gates.log)" = 7
if [[ "${1:-}" != --skip-lean ]]; then
  lean Variation.lean > "$temp/Variation.log"
  diff -u Variation.log "$temp/Variation.log"
  test "$(wc -l <Variation.log)" = 17
  if grep -Eq 'sorryAx|error:|warning:' Variation.log; then exit 1; fi
  echo '17 Lean statements, 15 UNSAT, 7 SAT'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
