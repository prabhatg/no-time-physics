set -eu
g++ -std=c++17 -O3 -ffp-contract=off -march=x86-64-v3 -mtune=generic drift.cpp -o drift
pids=()
for task in finer fast small;do
    python runlong.py "$task" &
    pids+=("$!")
done
for p in "${pids[@]}"; do wait "$p";done
