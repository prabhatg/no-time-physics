set -euo pipefail
g++ -O3 -std=c++17 -mpopcnt -ffp-contract=off direct.cpp -o ./direct
pids=()
for n in 10 30 50 80; do ./direct "$n" > "run$n.tmp" & pids+=("$!"); done
for pid in "${pids[@]}";do wait "$pid";done
cat run{10,30,50,80}.tmp > direct.dat
rm run{10,30,50,80}.tmp direct
