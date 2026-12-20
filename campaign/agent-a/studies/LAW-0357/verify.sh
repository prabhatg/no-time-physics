#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py Recoil.lean "$t"
(
cd "$t"
for p in gates band decay slopes secondary wave hessian improve hidden infrared tt ranging; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log tests.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in band.log decay.log slopes.log secondary.log wave.log hessian.log improve.log hidden.log infrared.log tt.log ranging.log sky.csv;do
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

        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(i,j,x,y)
print(f,'within tolerance')
PY
done
grep 'totals 21 UNSAT 24 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Recoil.lean | tee Recoil.log)
 diff -u Recoil.log "$t/Recoil.log"
 test "$(wc -l < Recoil.log)" = 61
 if grep -Eq 'sorryAx|error:|warning:' Recoil.log;then exit 1;fi
 echo '61 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
