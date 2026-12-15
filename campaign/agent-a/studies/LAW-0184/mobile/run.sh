set -eu
d=$1
pids=()
for i in ${@:2};do
 python -B solve.py "$d" "$i" 4 4 8 >"$d/$i.rows" &
 pids+=($!)
done
for j in "${pids[@]}";do wait "$j";done
(cd "$d";for i in ${@:2};do sha256sum "$i.rows";done)
