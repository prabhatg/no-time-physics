set -euo pipefail
tmp=$1
mkdir -p "$tmp"
sed 's/\.05\*mass/.05326/;s/warm=600/warm=10000/;s/18200000/71900000/' sample.cpp >"$tmp/run.cpp"
g++ -O3 -std=c++17 -ffp-contract=off "$tmp/run.cpp" -o "$tmp/sample"
"$tmp/sample" 2 6 24 0 1 1024 "$tmp/0.bin" >"$tmp/0.obs" & p=$!
"$tmp/sample" 2 6 24 1 1 1024 "$tmp/1.bin" >"$tmp/1.obs"
wait $p
(cd "$tmp"; sha256sum *.obs *.bin)
