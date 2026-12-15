set -euo pipefail
cd "$(dirname "$0")"
src=$1;out=$2; mkdir -p "$out"
g++ -O3 -ffp-contract=off -fcx-limited-range -Wno-return-type -std=c++17 read.cpp -o "$src/read"
jobs=()
for l in 8 6 4;do for b in 2 4;do for h in 0 1;do
 k=$b-$l-$h
 cp "$src/$k.obs" "$out"
 "$src/read" "$l" "$src/$k.bin" >"$out/$k.dat" 2>"$out/$k.check" &
 jobs+=("$!")
done;done;done
for j in "${jobs[@]}";do wait "$j";done
(cd "$out";sha256sum *.dat *.obs *.check)
