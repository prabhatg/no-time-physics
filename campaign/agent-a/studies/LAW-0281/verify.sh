#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 composite.sha256 micro.sha256 stability.sha256
test "$(grep -h 'depends on axioms' *.log */*.log |wc -l)" -eq 61
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' *.log */*.log;then exit 1;fi
if [[ ${1:-} != --skip-lean ]];then bash proof.sh Core |diff -u Core.log -;fi
for f in cluster exact response;do python "$f.py"|diff -u "$f.log" -;done
python plot.py|diff -u diagonal.svg -
python - <<'PY'
import subprocess, sys
from pathlib import Path
for f in ('lattice','finite'):
    s=subprocess.check_output([sys.executable,f+'.py'],text=True)
    for old,new in zip(Path(f+'.log').read_text().splitlines(),s.splitlines(),strict=True):
        for a,b in zip(old.split(),new.split(),strict=True):
            assert a==b or abs(float(a)-float(b))<2.e-8,(a,b)
PY
echo 'Cluster, spin holonomy, signed tensor and nine-probe checks passed'
for f in simplex microcheck direct vacuum gauge connection records;do bash "$f/replay.sh" "$@";done
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
