set -euo pipefail
cd "$(dirname "$0")"
mkdir -p "$1"
dir=$(realpath "$1")
g++ -O3 -ffp-contract=off -fcx-limited-range -std=c++17 run.cpp -o "$dir/run"
jobs=()
for set in 8-12-80 6-18-96 6-12-128 4-32-128 4-12-192;do
 IFS=- read -r l t n <<<"$set"
 for hot in 0 1;do
 f=$dir/$l-$t-$hot
 "$dir/run" "$l" "$t" "$hot" 160 "$n" 4 "$f.bin" >"$f.obs" &
 jobs+=("$!")
 done
done
for j in "${jobs[@]}";do wait "$j";done
(cd "$dir";sha256sum [0-9]*.bin *.obs)
