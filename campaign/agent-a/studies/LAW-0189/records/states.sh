set -euo pipefail
dst="$1"
g++ -O3 -ffp-contract=off -fcx-limited-range -std=c++17 ../base/run.cpp -o "$dst/run"
jobs=()
for hot in 0 1; do
  "$dst/run" 4 12 "$hot" 160 2 4 "$dst/$hot.bin" >"$dst/$hot.obs" &
  jobs+=("$!")
done
for j in "${jobs[@]}"; do wait "$j"; done
for beta in 2 4; do
  sed "s/gCoupling=2/gCoupling=$beta/" ../base/box.h > "$dst/box.h"
  g++ -iquote "$dst" -fmax-errors=3 -O3 -ffp-contract=off -fcx-limited-range -std=c++17 ../generate.cpp -o "$dst/new_sampler"
  jobs=()
for hot in 0 1; do
    "$dst/new_sampler" 4 2 "$hot" "$dst/$beta-$hot.bin" >"$dst/$beta-$hot.obs" &
  jobs+=("$!")
  done
  for j in "${jobs[@]}"; do wait "$j"; done
done
