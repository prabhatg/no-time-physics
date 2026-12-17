set -euo pipefail
cd "$(dirname "$0")"
data=$1
mkdir -p "$data"
jobs=()
for beta in 2 4;do
 d=$data/$beta
 mkdir -p "$d"
 sed "s/gCoupling=2/gCoupling=$beta/" base/box.h > "$d/box.h"
 g++ -I"$d" -O3 -ffp-contract=off -fcx-limited-range -std=c++17 generate.cpp -o "$d/sample"
 for l in 8 6 4;do
  n=96
  if [[ $l == 8 ]];then n=64;fi
  for start in 0 1;do
   path="$data/$beta-$l-$start"
   "$d/sample" "$l" "$n" "$start" "$path.bin" > "$path.obs" &
   jobs+=("$!")
  done
 done
done
for j in "${jobs[@]}";do wait "$j";done
(cd "$data";sha256sum *.bin *.obs)
