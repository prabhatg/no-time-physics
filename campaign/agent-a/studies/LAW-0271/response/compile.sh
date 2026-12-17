set -eu
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math -march=x86-64 -mtune=generic tangent.cpp -o tangent
