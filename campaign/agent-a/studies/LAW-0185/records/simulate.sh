set -euo pipefail
tmp=$1
mkdir -p "$tmp"
g++ -O3 -ffp-contract=off -std=c++17 heat.cpp -o "$tmp/heat"
python -B generate.py "$tmp"
pids=()
for f in "$tmp"/4-625-0-1.in "$tmp"/*.in;do
  if [[ -e ${f%.in}.dat ]];then continue;fi
  touch "${f%.in}.dat"
  "$tmp/heat" < "$f" > "${f%.in}.dat" &
  pids+=($!)
  if (( ${#pids[@]} >= 3 ));then wait "${pids[1]}";wait "${pids[2]}";pids=("${pids[0]}");fi
done
for p in "${pids[@]}";do wait "$p";done
(cd "$tmp";sha256sum *.dat)
