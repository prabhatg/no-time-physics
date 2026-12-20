#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py normal.json "$tmp"
(
cd "$tmp"
for t in gates bounds cross array_test response errors order importance sky; do python "$t.py" > "$t.log"; done
python chart.py
)
for f in gates.log bounds.log cross.log separation.svg; do cmp "$f" "$tmp/$f";echo "$f exact";done
for f in array_test.log response.log response.csv errors.log order.csv order.log importance.log sky.log; do
 if cmp -s "$f" "$tmp/$f"; then echo "$f exact";continue;fi
 python - "$f" "$tmp/$f" <<'PY'
import sys,math,re
def tok(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    if a==b:continue
    if sys.argv[1]=='order.csv':assert a.split(',')[:7]==b.split(',')[:7]
    if sys.argv[1]=='importance.log' and i:
        x,y=a.split(),b.split()
        assert x[:4]==y[:4]
        for j in (4,5,6,7):assert math.isclose(float(x[j]),float(y[j]),rel_tol=.002,abs_tol=1e-6)
        continue
    for x,y in zip(tok(a),tok(b),strict=True):
        if x!=y:assert ('.' in x or 'e' in x) and math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=2e-8),(i,x,y)
print(sys.argv[1],'within diagnostic tolerance')
PY
done
grep 'totals 17 UNSAT 9 SAT' gates.log
if [[ "${1:-}" != '--skip-lean' ]]; then
 cp Ports.lean Order.lean "$tmp"
 cd "$tmp"
 lean -o Ports.olean Ports.lean | tee Ports.log
 LEAN_PATH="${LEAN_PATH:-}:." lean Order.lean | tee Order.log
 cd - >/dev/null
 for f in Ports.log Order.log;do diff -u "$f" "$tmp/$f";done
 test "$(wc -l < Ports.log)" = 29
 test "$(wc -l < Order.log)" = 22
 if grep -Eq "sorryAx|error:|warning:" Ports.log Order.log; then exit 1; fi
 echo '29 imported and 22 new Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
