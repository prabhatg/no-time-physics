set -e
for f in early late;do g++ -std=c++17 -O3 -ffp-contract=off -march=x86-64-v3 -shared -Wall -fPIC "$f.cpp" -o "$f.so";done
