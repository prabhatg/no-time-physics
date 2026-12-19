set -eu
g++ -O3 -std=c++17 -mpopcnt phase.cpp -o ./phase
./phase >phase.log
