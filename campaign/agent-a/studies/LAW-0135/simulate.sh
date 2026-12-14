#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256 B.sha256
for f in b[1-8]_*.py; do
  name="${f%.py}"
  python3 -I "$f" > "$name.log"
  if [[ "$name" != b7_kappa ]]; then diff -u "$name.txt" "$name.log"; fi
done
python3 -I - <<'PY'
for path in ['b7_kappa.txt','b7_kappa.log']:
    a,b=open(path).read().splitlines()
    assert float(a.split()[-1])<1e-18
    assert all(abs(float(y)-1)<1e-10 for y in b.split()[-2:])
    print(path,a,b)
PY
for name in loops geometry profiles observer closure solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 55
test "$(grep -cx sat standalone.log)" = 10
for f in Matching Band; do lean "$f.lean" >"$f.log"; done
test "$(cat Matching.log Band.log | grep -c "^'")" = 33
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Matching.log Band.log solver.log standalone.log; then exit 1; fi
python chart.py
cat b[1-8]*.log loops.log geometry.log profiles.log observer.log closure.log solver.log Matching.log Band.log
