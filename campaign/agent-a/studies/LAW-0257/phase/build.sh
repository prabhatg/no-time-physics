for f in area initial;do g++ -std=c++17 -O3 -Wall -ffp-contract=off -march=x86-64-v3 -shared -fPIC "$f.cpp" -o "$f.so";done
