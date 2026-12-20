#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo "Manifest passed"
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py Source.lean "$t"
(
cd "$t"
for p in weights gates ball exchange star regions; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log tests.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in weights.log ball.log exchange.log star.log regions.log regions.csv;do
 if cmp -s "$f" "$t/$f";then echo "$f exact";continue;fi
 python - "$f" "$t/$f" <<'PY'
import math,re,sys
f,g=sys.argv[1:]
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for i,(a,b) in enumerate(zip(open(f),open(g),strict=True)):
    if a==b:continue
    if f=='regions.csv':
        x,y=a.split(','),b.split(',')
        assert x[:8]==y[:8]
        assert math.isclose(float(x[8]),float(y[8]),abs_tol=2e-8,rel_tol=2e-5)
        if x[9]!=y[9]:assert math.isclose(float(x[9]),float(y[9]),abs_tol=2e-6,rel_tol=2e-6)
        continue
    for x,y in zip(parts(a),parts(b),strict=True):
        if x==y:continue
        assert '.' in x or 'e' in x,(i,x,y)
        assert math.isclose(float(x),float(y),rel_tol=3e-6,abs_tol=3e-8),(i,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 16 UNSAT 14 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Source.lean | tee Source.log)
 diff -u Source.log "$t/Source.log"
 test "$(wc -l < Source.log)" = 31
 if grep -Eq 'sorryAx|error:|warning:' Source.log;then exit 1;fi
 echo '31 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
