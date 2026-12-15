set -eu
out=$1
mkdir -p "$out"
sed 's/warm=600/warm=10000/;s/18200000/19200000/' sample.cpp >"$out/long.cpp"
g++ -O3 -std=c++17 -ffp-contract=off "$out/long.cpp" -o "$out/sample"
pids=()
for tag in 2401 2411 3401 3411 2601 2611; do
 "$out/sample" "${tag:0:1}" "${tag:1:1}" 12 "${tag:2:1}" 1 128 "$out/$tag.bin" >"$out/$tag.obs" &
 pids+=($!)
done
for p in "${pids[@]}";do wait "$p";done
(cd "$out" && sha256sum *.obs *.bin)
bash fermions.sh "$out"
