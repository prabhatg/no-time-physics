set -euo pipefail
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off evolve.cpp -o "$dir/evolve"
python gauge.py
for tag in 1_0 3_0 5_0 5_1;do
    "$dir/evolve" 1 <"ladder$tag.dat" >"wave$tag.csv"
done
"$dir/evolve" 1.12 <ladder5_0.dat >fine.csv
