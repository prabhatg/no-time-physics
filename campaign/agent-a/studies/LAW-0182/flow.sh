set -eu
out=$1
mkdir -p "$out"
python -B flowgen.py >"$out/flow.cpp"
g++ -O3 -std=c++17 -ffp-contract=off "$out/flow.cpp" -o "$out/flow"
for L in 4 6 8;do
 pids=()
 for mode in 0 1 2;do
 for hot in 0 1;do
  "$out/flow" "$L" "$hot" .10652 "$mode" 2 >"$out/g$mode$L$hot" &
  pids+=($!)
 done
 done
 for p in "${pids[@]}";do wait "$p";done
done
(cd "$out";sha256sum g*)
