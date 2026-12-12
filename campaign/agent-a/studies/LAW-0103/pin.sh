set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off wave.cpp -o "$work/wave"
awk 'NR==2{$3=0}1' graph20_0.txt | "$work/wave" 1 > pin.csv
