#!/usr/bin/env bash
set -eu
sed -e 's/ u2=A\/C,pi/ pi/' -e '/^double sq/i double u2;' -e 's/assert(argc==10 || argc==11);/assert(argc==12);u2=sq(atof(argv[11]));/' -e 's/argc==11/argc==12/g' -e 's/x<450/x<1800/' -e 's/pow(b\*C/pow(b*C/' ../vacuum.cpp > "$1/low.cpp"
g++ -O3 -std=c++17 -ffp-contract=off "$1/low.cpp" -o "$1/low"
g++ -O3 -fPIC -std=c++17 -shared propagate.cpp -o "$1/propagate.so"
