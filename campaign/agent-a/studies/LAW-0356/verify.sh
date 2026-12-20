#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp sources.csv audit.md *.py Support.lean "$t"
(
cd "$t"
for p in gates history motion bounds angular transfer rival physical records curvature curved color; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log history.log test.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in motion.log bounds.log angular.log transfer.log rival.log physical.log records.log curvature.log curved.log color.log lines.csv;do
 if cmp -s "$f" "$t/$f";then echo "$f exact";continue;fi
 python - "$f" "$t/$f" <<'PY'
import math,re,sys
f,g=sys.argv[1:]
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(f),open(g),strict=True)):
    if a==b:continue
    for j,(x,y) in enumerate(zip(parts(a),parts(b),strict=True)):
        if x==y:continue
        rel,ab=3e-6,2e-10
        if f=='records.log' and i in (6,7,8): assert x==y
        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(i,j,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 20 UNSAT 31 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Support.lean | tee Support.log)
 diff -u Support.log "$t/Support.log"
 test "$(wc -l < Support.log)" = 48
 if grep -Eq 'sorryAx|error:|warning:' Support.log;then exit 1;fi
 echo '48 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
