for f in initial area first cube mean lowinitial lowarea;do g++ -march=x86-64-v3 -O3 -Wall -ffp-contract=off -std=c++17 -shared -fPIC "$f.cpp" -o "$f.so";done
