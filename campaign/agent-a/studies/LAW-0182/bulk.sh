set -eu
out=$1
mkdir -p "$out"
g++ -O3 -std=c++17 -ffp-contract=off bulk.cpp -o "$out/bulk"
for m in .1 .10652 .14 .17 .2 .23 .26 .29 .33 .4; do
 pids=()
 for L in 4 6; do
 for hot in 0 1;do
  "$out/bulk" "$L" "$hot" "$m" /dev/null 2 >"$out/b$L$hot$m" &
  pids+=($!)
 done
 done
 for p in "${pids[@]}";do wait "$p";done
done
(cd "$out";sha256sum b[46]*)
