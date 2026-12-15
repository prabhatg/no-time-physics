set -eu
g++ -O3 -std=c++17 -ffp-contract=off -shared -fPIC -mpopcnt stats.cpp -o "$1/stats.so"
PYTHONPATH=.. python -B collect.py "$1"
