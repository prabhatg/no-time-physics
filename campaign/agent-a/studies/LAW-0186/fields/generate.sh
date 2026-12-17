set -euo pipefail
out=$1
mkdir -p "$out"
g++ -std=c++17 -O3 -ffp-contract=off joint.cpp -o "$out/joint"
pids=()
for k in 8.12.384 12.12.192 16.12.128 12.20.128;do
 IFS=. read -r l t n <<< "$k"
 for h in 0 1;do
   tag=$l-$t-$h
   "$out/joint" "$l" "$t" "$h" 600 "$n" 4 "$out/$tag.bin" >"$out/$tag.obs" &
   pids+=($!)
 done
done
for p in "${pids[@]}";do wait "$p";done
(cd "$out" && sha256sum *.obs *.bin)
