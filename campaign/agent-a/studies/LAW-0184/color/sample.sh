set -euo pipefail
tmp=$1
mkdir -p "$tmp"
g++ -O3 -ffp-contract=off -std=c++17 -fPIC -shared exact.cpp -o "$tmp/color.so"
for h in 0 1;do
    python3 -B fields.py "$tmp" "$h" 24 >"$tmp/$h.plus" &
    if [ "$h" = 0 ];then cold=$!;else hot=$!;fi
done
wait "$cold"
wait "$hot"
for h in 0 1;do
    cut -d' ' -f1-24 "$tmp/$h.plus" >"$tmp/$h"
    cut -d' ' -f25-26 "$tmp/$h.plus" >"$tmp/$h.add"
done
cmp "$tmp/0" cold.dat
cmp "$tmp/1" hot.dat
