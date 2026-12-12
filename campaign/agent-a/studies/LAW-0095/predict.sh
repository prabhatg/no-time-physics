set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=${WORKERS:-5}
function grid_run () {
 local n=$1 h=$2 b=$3
 shift 3
 local pids=()
 for ((j=0;j<W;j++)); do python stationary.py "$n" "$j" "$W" "$h" "$b" "$@" & pids+=($!); done
 for id in "${pids[@]}"; do wait "$id"; done
 python combine.py "$n" "$W" "$h" "$b" "$@" >"grid${n}_${h}_${b}.log"
}
grid_run 320 68 12
grid_run 640 68 12
grid_run 640 80 16 0 10 8 6
