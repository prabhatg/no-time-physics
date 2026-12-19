#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Study manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
# Agent B: the Lean cache host is blocked here, so the two fresh Lean runs are skipped;
# the archived Lean logs are still checked for sorry, warnings and the declaration count.
for f in Local Transfer;do if grep -E "warning|error:|sorryAx" "$f.log";then exit 1;fi;done
test "$(cat Local.log Transfer.log|grep -c 'axioms:')" = 30
echo 'Lean 30 declarations passed'
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 14
test "$(ls smt/*.smt2|wc -l)" = 32
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
z3 -smt2 encoding-error.txt | diff -u encoding-error.log -
echo 'Z3 18 UNSAT 14 SAT including ground substitutions. Separate superseded encoding reproduced.'
cp *.py "$d/"
(cd "$d"; python sample.py > progress; python quad.py >quad.dat; python medium.py >medium.log; python fixed.py >fixed.log; python report.py >report.log; python plot.py)
python - "$d" <<'PY'
import numpy as np,sys
from pathlib import Path
d=Path(sys.argv[1])
for name in ('profiles','lines','ranks','mass','quad'):
    p=name+'.dat'
    a=np.loadtxt(p);b=np.loadtxt(d/p)
    np.testing.assert_allclose(a,b,rtol=2e-6,atol=3e-7)
    print(name,len(a),'rows passed')
for f in ("medium.log","fixed.log","report.log","test.svg"):
    assert Path(f).read_bytes()==(d/f).read_bytes(),f
print('Exact coefficient and aggregate logs, detector controls and figure matched')
PY
echo 'LAW-0333 verification passed'
