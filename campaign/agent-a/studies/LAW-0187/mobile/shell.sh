set -euo pipefail
cd "$(dirname "$0")";src=$(realpath "$1");out=$(realpath "$2");mkdir -p "$out"
g++ -O3 -fcx-limited-range -ffp-contract=off -std=c++17 -Wno-return-type shell.cpp -o "$src/shell"
jobs=()
for file in "$src"/[0-9]*.bin;do
 IFS=- read -r l t h <<<"${file##*/}"
 tag=${file##*/};tag=${tag%.bin}
 "$src/shell" "$l" "$t" "$file" >"$out/$tag.shell" &
 jobs+=("$!")
done
for j in "${jobs[@]}";do wait "$j";done
(cd "$out";sha256sum * )
