#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py "$tmp"
(
cd "$tmp"
for t in gates bounds cones readout curvature nested tube; do python "$t.py" > "$t.log"; done
python chart.py
)
for f in gates.log bounds.log cones.csv precision.svg; do cmp "$f" "$tmp/$f";echo "$f exact";done
for f in cones.log readout.log curvature.log nested.log nested.csv tube.log; do
  if cmp -s "$f" "$tmp/$f"; then echo "$f exact";continue;fi
  python - "$f" "$tmp/$f" <<'PY'
import re,math,sys
def tok(x):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',x)
for i,(x,y) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    if x==y:continue
    if sys.argv[1]=='nested.csv':assert x.rsplit(',',1)[0]==y.rsplit(',',1)[0]
    for a,b in zip(tok(x),tok(y),strict=True):
        if a!=b:
            assert ('.' in a or 'e' in a) and math.isclose(float(a),float(b),rel_tol=2e-6,abs_tol=2e-7),(i,a,b)
print(sys.argv[1],'matched within display tolerance')
PY
done
grep 'totals 12 UNSAT 13 SAT' gates.log
if [[ "${1:-}" != '--skip-lean' ]]; then
  lean Ports.lean | tee "$tmp/Ports.log"
  diff -u Ports.log "$tmp/Ports.log"
  test "$(wc -l < Ports.log)" = 29
  if grep -Eq "sorryAx|error:|warning:" Ports.log; then exit 1; fi
  echo '29 Lean statements passed'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
