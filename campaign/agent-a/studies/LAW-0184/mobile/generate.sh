set -eu
o=$1
mkdir -p "$o"
g++ -std=c++17 -O3 -ffp-contract=off generate.cpp -o "$o/generate"
jobs184=()
for i in 0 1;do
 for spec in "4 4 8 48 1 .10652" "4 4 8 48 2 .0668";do
   set -- $spec
   "$o/generate" "$1" "$2" "$3" "$i" "$4" "$5" "$6" "$o/$5$i.bin" >"$o/$5$i.obs" &
   jobs184+=($!)
 done
done
for j in "${jobs184[@]}"; do wait "$j";done
(cd "$o";sha256sum *.bin *.obs)
