#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256
pids=()
if [ "${1:-}" != --skip-lean ];then
 (bash proof.sh | diff -u Local.log -) & pids+=("$!")
fi
for name in geometry gauge waves sources relic;do
 bash "$name/replay.sh" "$@" > /dev/null & pids+=("$!")
done
for name in exact contact force bridge bath;do
 python "$name.py"|diff -u "$name.log" -
done
(cd long; python score.py | diff -u score.log -;sha256sum --quiet -c ../chart.sha256)
for p in "${pids[@]}";do wait "$p";done
test "$(grep -c '^.LocalTest\.' Local.log)" -eq 16
if grep -E 'sorryAx|warning|error' Local.log;then exit 1;fi
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 40
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 13
echo 'LAW-0273 local and gauge proofs, response, thresholds, populations, waves and force checks passed'
