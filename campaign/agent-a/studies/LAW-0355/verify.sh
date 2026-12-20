#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp history.csv review{255,290,325}.md *.py Variation.lean "$t"
(
cd "$t"
for p in gates history network stress response instrument interaction order; do python "$p.py" > "$p.log";done
)
for f in gates.log history.log; do cmp "$f" "$t/$f";echo "$f exact";done
for f in network.log stress.log stress.csv response.log instrument.log interaction.log order.log order.csv;do
 if cmp -s "$f" "$t/$f";then echo "$f exact";continue;fi
 python - "$f" "$t/$f" <<'PY'
import math,re,sys
f,g=sys.argv[1:]
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(f),open(g),strict=True)):
    if a==b:continue
    for j,(x,y) in enumerate(zip(parts(a),parts(b),strict=True)):
        if x==y:continue
        rel,ab=2e-6,1e-14
        if f=='order.csv' or (f=='stress.csv' and j<3):assert x==y
        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(i,j,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 22 UNSAT 21 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Variation.lean | tee Variation.log)
 diff -u Variation.log "$t/Variation.log"
 test "$(wc -l < Variation.log)" = 39
 if grep -Eq 'sorryAx|error:|warning:' Variation.log;then exit 1;fi
 echo '39 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
