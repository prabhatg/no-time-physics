set -eu -o pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
g++ -O3 -march=native solve.cpp -o "$tmp/solve"
g++ -O3 -march=native check.cpp -o "$tmp/check"
for arg in "$@";do
 read L J R mode <<<"$arg"
 python bound.py "$L" "$J" "$R" > "$tmp/grid"
 "$tmp/solve" $mode < "$tmp/grid" | "$tmp/check" "$tmp/grid" $mode
done
