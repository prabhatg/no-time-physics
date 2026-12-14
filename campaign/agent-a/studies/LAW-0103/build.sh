set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off wave.cpp -o "$work/wave"
python model.py
"$work/wave" 1 <graph9_0.txt >small.csv
"$work/wave" 1 <graph20_0.txt >joint.csv
"$work/wave" 1.13 <graph20_0.txt >refine.csv
"$work/wave" 1 <graph20_1.txt >cut.csv
