#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
for f in freeze prior AgentB; do sha256sum -c "$f.sha256"; done
for f in i1_two_loop i2_disk_crossing j1_branches; do
    python3 -I "$f.py" >"$f.log"
    if diff -u -L "$f.out" -L "$f.log" "$f.out" "$f.log" >"$f.diff";then
        echo MATCH >"$f.diff"
    else
        test "$f" = j1_branches
        python3 -I - <<'PY'
a,b=[open('j1_branches.'+p).read().splitlines() for p in ('out','log')]
d=[(x,y) for x,y in zip(a,b,strict=True) if x!=y]
assert len(d)==1
for line in d[0]:
    assert 'max |photon-graviton block|' in line and abs(float(line.split()[-1]))<1e-14
PY
    fi
    cat "$f.diff"
done
for f in gravity geometry spectrum controls circle solver; do
    python "$f.py" >"$f.log"
    cat "$f.log"
done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 37
test "$(grep -cx sat standalone.log)" = 11
for f in Compact Transfer;do lean "$f.lean" >"$f.log";done
test "$(cat Compact.log Transfer.log | grep -c "^'")" = 31
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Compact.log Transfer.log solver.log standalone.log;then exit 1;fi
cat Compact.log Transfer.log
python chart.py
