set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off wave.cpp -o "$work/wave"
"$work/wave" 1 1 <graph20_0.txt >split.csv
"$work/wave" 1 2 <graph20_0.txt >square.csv
"$work/wave" 1.08 2 <graph20_0.txt >square2.csv
"$work/wave" 1 3 <graph20_0.txt >direct.csv
