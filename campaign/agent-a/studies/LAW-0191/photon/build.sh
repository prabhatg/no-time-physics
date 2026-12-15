set -euo pipefail
g++ -fPIC -shared -O3 -ffp-contract=off -std=c++17 hessian.cpp -o "$1"
