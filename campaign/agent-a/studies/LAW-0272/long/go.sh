set -eu
g++ -std=c++17 -O3 -ffp-contract=off -march=x86-64-v3 -mtune=generic drift.cpp -o drift
python runlong.py bigger & pid=$!
python runlong.py third
wait "$pid"
