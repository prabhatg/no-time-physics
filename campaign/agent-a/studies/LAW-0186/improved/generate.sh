set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d);trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -fno-math-errno box.cpp -o "$tmp/run"
"$tmp/run" >&2
for l in 4 6 8; do
 for b in 2 4 8;do
  for h in 0 1;do "$tmp/run" "$l" 12 "$b" "$h" 320; done
 done
done
