set -eu
g++ -O3 -ffp-contract=off -std=c++17 temper.cpp -o "$1/temper"
for t in 1 0;do for h in 0 1;do "$1/temper" "$h" "$t" >"$1/t$t$h";done;done
(cd "$1" && sha256sum t[01]*)
