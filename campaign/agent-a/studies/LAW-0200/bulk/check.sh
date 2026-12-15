set -eo pipefail
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math verify.cpp -o "$1/check"
python mesh.py | "$1/check"
