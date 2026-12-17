set -eu
out=$1
mkdir -p "$out"
sed 's/\.05\*mass/.05326/;s/warm=600/warm=10000/;s/18200000/20200000/' sample.cpp >"$out/target.cpp"
g++ -O3 -std=c++17 -ffp-contract=off "$out/target.cpp" -o "$out/sample"
pids=()
for tag in 2601 2611; do
 "$out/sample" 2 6 12 "${tag:2:1}" 1 128 "$out/$tag.bin" >"$out/$tag.obs" &
 pids+=($!)
done
for p in "${pids[@]}";do wait "$p";done
(cd "$out" && sha256sum *.obs *.bin)
sed 's/2401 2411 3401 3411 //' fermions.sh |bash -s "$out"
