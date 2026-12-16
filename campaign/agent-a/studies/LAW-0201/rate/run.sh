set -eo pipefail
g++ -std=c++17 -ffp-contract=off -fno-fast-math -O3 D.cpp -o "$1/D"
python grid.py | "$1/D"
