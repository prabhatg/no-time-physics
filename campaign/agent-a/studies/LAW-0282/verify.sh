#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 flux.sha256 extension.sha256 critical.sha256
test "$(grep -hE 'depends on axioms|does not depend on any axioms' *.log */*.log|wc -l)" -eq 53
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' *.log */*.log;then exit 1;fi
if [[ ${1:-} != --skip-lean ]];then bash proof.sh Core |diff -u Core.log -;fi
for f in chain challenge transfer d4 compare;do python "$f.py" |diff -u "$f.log" -;done
python plot.py |diff -u plane.svg -
python - <<'PY'
import subprocess,sys,math
from pathlib import Path
new=subprocess.check_output([sys.executable,'critical.py'],text=True).splitlines()
for old,row in zip(Path('critical.log').read_text().splitlines(),new,strict=True):
    for a,b in zip(old.split(),row.split(),strict=True):
        assert a==b or math.isclose(float(a),float(b),rel_tol=2e-7,abs_tol=1e-9)
PY
echo 'Transfer, flux, remainder, nine responses, reflected probes and collective test passed'
for f in cell gas parity metric bound characters poles records;do bash "$f/replay.sh" "$@";done
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 25
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 14
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
