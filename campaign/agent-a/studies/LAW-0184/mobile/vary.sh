set -eu
o=$1
pids=()
for i in 10 30 40; do
 for h in 0.8 1.2;do
 python -B vary.py "$o" "$i" "$h" >"$o/$i.$h.var" &
 pids+=($!)
 done
done
for j in "${pids[@]}";do wait "$j";done
(cd "$o";sha256sum *.var)
