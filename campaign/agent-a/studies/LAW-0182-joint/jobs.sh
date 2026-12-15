set -euo pipefail
tmp=$1
export PYTHONPATH="$tmp:$PYTHONPATH"
python -B adapt.py >"$tmp/anis.py"
pids=()
for k in {0..7};do
 python -B sample.py "$tmp" "$k" >"$tmp/part$k" &
 pids+=($!)
done
for id in "${pids[@]}";do wait "$id";done
cat "$tmp"/part[0-7] >"$tmp/joint.dat"
