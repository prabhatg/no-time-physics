set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
pids=()
for part in decouple seed sky width transport;do
    bash "$part/replay.sh" &
    pids+=("$!")
done
if [ "${1:-}" != --skip-lean ];then
    for name in Trace Center Sphere Light;do
        (bash proof.sh "$name" | diff -u "$name.log" -) &
        pids+=("$!")
    done
fi
for pid in "${pids[@]}";do wait "$pid";done
if grep -E 'sorryAx|warning|error' Trace.log Center.log Sphere.log Light.log; then exit 1;fi
python light.py|diff -u light.log -
(cd transport;python last.py|diff -u last.log -)
(cd sky;python last.py|diff -u last.log -)
python barrier.py|diff -u barrier.log -
python tests.py|diff -u tests.log -
echo 'Trace and release bounds, Z3 controls and stored theorem logs verified'
