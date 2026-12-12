set -euo pipefail
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off evolve.cpp -o "$dir/evolve"
for i in 0.5 2; do
  awk -v a="$i" 'NF==3 && NR>1 && $1>0 && $3<0 {$3*=a} {print}' ladder3_0.dat | "$dir/evolve" 1 >speed$i.csv
done
