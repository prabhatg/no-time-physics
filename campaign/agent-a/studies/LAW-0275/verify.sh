#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 domain.sha256
if [[ ${1:-} != --skip-lean ]];then bash proof.sh |diff -u Exchange.log -;fi
if grep -E 'warning|error|sorryAx' Exchange.log */*.log |grep -E 'sorryAx|lean:[0-9]+';then exit 1;fi
test "$(grep -h 'depends on axioms' Exchange.log */*.log|wc -l)" -eq 23
python exact.py|diff -u exact.log -
for f in math physical record drift external cmb;do bash "$f/replay.sh" "$@";done
(cd sky;python projection.py|diff -u projection.log -; python joint.py|diff -u scores.log -)
echo 'Positive and coherent cone fits passed'
bash signed/replay.sh
grep -hE ' (un)?sat$' *.log */*.log |awk '{print $NF}'|sort|uniq -c
