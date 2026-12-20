#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py Transfer.lean "$t"
(
cd "$t"
for p in gates source predict comp local bath order rapid loop score repair metric drift joint rotation; do python "$p.py" > "$p.log";done
python figure.py
)
for f in gates.log transfer.svg; do cmp "$f" "$t/$f";echo "$f exact";done
for f in source.log predict.log comp.log local.log bath.log order.log rapid.log loop.log score.log repair.log metric.log drift.log joint.log rotation.log cal.dat held.dat;do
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
python - "$t" <<'PY'
from pathlib import Path
import numpy as np,sys
def check(d):
    groups={}
    for s in (Path(d)/'extreme.dat').read_text().splitlines():
        name,sign,*vals=s.split()
        m,*v=map(float,vals)
        assert 4-1e-8<=m<=8+1e-8
        groups.setdefault((name,sign),[]).append((m,v))
    assert len(groups)==6
    result=[]
    for k in sorted(groups):
        assert len(groups[k])==7
        for t in (0,-2,-4,4):
            result.append(sum(np.outer(v,v)/(1-t/m**2) for m,v in groups[k]))
    return np.array(result)
assert np.max(abs(check('.')-check(sys.argv[1])))<1e-8
print('extreme.dat all 6 exchange spectra agree through 4 projections each')
PY
grep 'totals 19 UNSAT 22 SAT' gates.log
if [ "${1:-}" != "--skip-lean" ]; then
 (cd "$t"; lean Transfer.lean | tee Transfer.log)
 diff -u Transfer.log "$t/Transfer.log"
 test "$(wc -l < Transfer.log)" = 49
 if grep -Eq 'sorryAx|error:|warning:' Transfer.log;then exit 1;fi
 echo '49 Lean declarations checked'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
