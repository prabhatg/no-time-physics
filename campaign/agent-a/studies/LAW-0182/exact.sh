set -eu
out=$1
mkdir -p "$out"
g++ -O3 -std=c++17 -ffp-contract=off -fPIC -shared exact.cpp -o "$out/exact.so"
pids=()
for m in .10652 .2 .33;do
 for h in 0 1;do
  python -B exact.py "$out" "$m" "$h" >"$out/e$h$m" &
  pids+=($!)
 done
done
for p in "${pids[@]}";do wait "$p";done
(cd "$out";sha256sum e[01]*)
