g++ -O3 -march=x86-64-v3 -ffp-contract=off -std=c++17 -fPIC -shared -Wall rotor.cpp -o rotor.so
g++ -O3 -march=x86-64-v3 -ffp-contract=off -std=c++17 -fPIC -shared -Wall modes.cpp -o modes.so
g++ -O3 -march=x86-64-v3 -ffp-contract=off -std=c++17 -fPIC -shared -Wall line.cpp -o line.so
