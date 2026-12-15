set -euo pipefail
tmp=$1
pids=()
for k in {0..3};do
 python3 -B sea36.py "$tmp" "$k" >"$tmp/part$k" &
 pids+=($!)
done
for p in "${pids[@]}";do wait "$p";done
cat "$tmp"/part[0-3] >"$tmp/rows"
(cd "$tmp";sha256sum rows)
