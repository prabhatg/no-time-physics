#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py Noise.lean "$t"
(
cd "$t"
for p in gates ward cut bands windows channels detector order torsion decohere sj; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log tests.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in ward.log cut.log bands.csv bands.log windows.csv windows.log channels.log detector.log order.csv order.log torsion.log decohere.log sj.csv sj.log;do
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
        if f in ('sj.csv','sj.log'): rel=3e-5
        if f in ('detector.log','cut.log'):ab=1e-11
        if f=='windows.log':ab=1e-290
        if f=='order.csv' and j<10:assert x==y
        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(i,j,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 21 UNSAT 11 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Noise.lean | tee Noise.log)
 diff -u Noise.log "$t/Noise.log"
 test "$(wc -l < Noise.log)" = 45
 if grep -Eq 'sorryAx|error:|warning:' Noise.log;then exit 1;fi
 echo '45 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
