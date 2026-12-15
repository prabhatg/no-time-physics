set -eo pipefail
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math sum.cpp -o "$1/sum"
python jets.py |"$1/sum"
