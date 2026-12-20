#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py normal.json Cycle.lean "$t"
(
cd "$t"
for p in gates cycle ordercheck soft starcheck relic cone joint pivot importance; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log tests.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in cycle.log trials.csv ordercheck.log soft.log starcheck.log relic.log cone.log joint.log pivot.log importance.log;do
 if cmp -s "$f" "$t/$f";then echo "$f exact";continue;fi
 python - "$f" "$t/$f" <<'PY'
import math,re,sys
f,g=sys.argv[1:]
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(f),open(g),strict=True)):
    if a==b:continue
    for j,(x,y) in enumerate(zip(parts(a),parts(b),strict=True)):
        if x==y:continue
        rel,ab=2e-5,0.
        if f in ('cycle.log','trials.csv'):ab=2e-8
        if f in ('cone.log','joint.log','pivot.log','importance.log'):
            rel=3e-4
            if (f=='cone.log' and j in (7,8)) or (f=='importance.log' and j in (5,7)) or (f=='pivot.log' and j==5):
                rel,ab=.03,2e-7
        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(i,j,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 20 UNSAT 13 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Cycle.lean | tee CycleLean.log)
 diff -u CycleLean.log "$t/CycleLean.log"
 test "$(wc -l < CycleLean.log)" = 41
 if grep -Eq 'sorryAx|error:|warning:' CycleLean.log;then exit 1;fi
 echo '41 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
