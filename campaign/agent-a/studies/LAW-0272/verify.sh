#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256
pids=()
if [ "${1:-}" != --skip-lean ];then
  (bash proof.sh | diff -u Match.log -) & pids+=("$!")
fi
for dir in running track thermal elastic axion dark;do
    bash "$dir/replay.sh" > /dev/null & pids+=("$!")
done
for name in charges spectrum;do python "$name.py" | diff -u "$name.log" -;done
(cd long;sha256sum --quiet -c design.sha256
for name in lattice partners summary posterior;do python "$name.py" | diff -u "$name.log" -;done)
for p in "${pids[@]}";do wait "$p";done
(cd long;python chart.py|diff -u chart.svg -)
test "$(grep -c '^.Paired\.' Match.log)" -eq 18
if grep -E 'sorryAx|warning|error' Match.log;then exit 1;fi
echo 'LAW-0272 mass, anomaly, response, gauge, thermal, relic, elastic and stored field checks passed'
