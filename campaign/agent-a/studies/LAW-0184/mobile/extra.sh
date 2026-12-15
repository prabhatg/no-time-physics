set -eu
o=$1
pids=()
for i in 3 4 5 6;do
 x=.10652
 if (( i >= 5 ));then x=.0668;fi
 "$o/generate" 4 4 8 0 48 "$i" "$x" "$o/${i}0.bin" >"$o/${i}0.obs" &
 pids+=($!)
done
for j in "${pids[@]}";do wait "$j";done
(cd "$o";sha256sum [3456]0.bin [3456]0.obs)
