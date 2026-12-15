set -euo pipefail
dir=$1
s=$2
g++ -fcx-limited-range -std=c++17 -O3 -ffp-contract=off "$s.cpp" -o "$dir/$s"
pids=()
for file in "$dir"/*.bin;do
  IFS=- read -r l t h <<< "${file##*/}"
  "$dir/$s" "$l" "$t" "$file" >"${file%.bin}.$s" &
  pids+=($!)
done
for p in "${pids[@]}";do wait "$p";done
(cd "$dir" && sha256sum *."$s")
