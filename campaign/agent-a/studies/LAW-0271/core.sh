set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extension.sha256 replication.sha256
pids=()
bash comparison/replay.sh "$@" & pids+=("$!")
if [ "${1:-}" != --skip-lean ]; then
 (bash proof.sh | diff -u Traffic.log -) & pids+=("$!")
fi
for d in doublet inverse pressure occupation trace width;do
    bash "$d/replay.sh" & pids+=("$!")
done
for pid in "${pids[@]}";do wait "$pid";done
test "$(grep -c 'depends on axioms' Traffic.log)" -eq 12
if grep -E 'sorryAx|warning|error' Traffic.log;then exit 1;fi
(cd response;python stats.py|diff -u stats.log -)
for name in tests compare cut portal;do python "$name.py"|diff -u "$name.log" -;done
echo 'Kinematics, rate rivals, spectral fits and portal test passed'
