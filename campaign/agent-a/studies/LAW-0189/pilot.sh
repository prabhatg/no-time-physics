set -euo pipefail
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
g++ -O3 -ffp-contract=off -fcx-limited-range -std=c++17 base/run.cpp -o "$w/run"
for hot in 0 1; do "$w/run" 6 12 "$hot" 160 32 4 "$w/6-12-$hot.bin" > "$w/$hot.obs";done
bash meters/replay.sh "$w/unused" "$w"
