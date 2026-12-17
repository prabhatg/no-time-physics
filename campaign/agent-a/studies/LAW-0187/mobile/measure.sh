set -euo pipefail
cd "$(dirname "$0")"
src=$(realpath "$1")
out=$(realpath "$2")
mkdir -p "$out"
g++ -O3 -fcx-limited-range -ffp-contract=off -std=c++17 measure.cpp -o "$src/measure"
jobs=()
for file in "$src"/[0-9]*.bin;do
 IFS=- read -r l t h <<<"${file##*/}"
 tag=${file##*/};tag=${tag%.bin}
 cp "$src/$tag.obs" "$out/$tag.obs"
 ( "$src/measure" "$l" "$t" "$file" >"$out/$tag.corr" 2>"$out/$tag.check"
 if [[ $t == 12 ]]; then "$src/measure" "$l" "$t" "$file" heavy >"$out/$tag.heavy" 2>>"$out/$tag.check";fi ) &
 jobs+=("$!")
done
for j in "${jobs[@]}";do wait "$j";done
(cd "$out";sha256sum * )
