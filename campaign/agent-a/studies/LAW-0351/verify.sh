#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py *.lean normal.json legacy.csv "$t"
(
cd "$t"
for i in gates dimension entropy reviewer gravity probes transfer; do python "$i.py" > "$i.log"; done
python plot.py
)
for f in gates.log intervals.csv tests.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in dimension.log entropy.log entropy.csv reviewer.log gravity.log probes.log channels.csv transfer.log; do
 if cmp -s "$f" "$t/$f";then echo "$f exact";continue;fi
 python - "$f" "$t/$f" <<'PY'
import sys,math,re
f,g=sys.argv[1:]
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(f),open(g),strict=True)):
    if a==b: continue
    if f=='entropy.csv':assert a.split(',')[:-1]==b.split(',')[:-1]
    if f=='gravity.log' and i>=26:
        assert a.split()[:3]==b.split()[:3]
        for j,(x,y) in enumerate(zip(a.split()[3:],b.split()[3:],strict=True)):
            assert abs(float(x)-float(y)) < [2e-6,2e-5,2e-5,1e-5,2e-6,2e-6,2e-8,2e-6,2e-6][j]
        continue
    for x,y in zip(parts(a),parts(b),strict=True):
        if x!=y:assert ('.' in x or 'e' in x) and math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=2e-8),(i,x,y)
print(f,'within numerical tolerance')
PY
done
grep 'totals 18 UNSAT 11 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ];then
 (cd "$t"; lean Trace.lean > Trace.log)
 diff -u Trace.log "$t/Trace.log"
 test "$(wc -l < Trace.log)" = 38
 if grep -Eq 'sorryAx|error:|warning:' Trace.log;then exit 1;fi
 echo '38 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
